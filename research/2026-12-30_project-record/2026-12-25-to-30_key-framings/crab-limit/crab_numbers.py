"""Test 11, "how wide may a voxel be, by the Crab's fastest electrons?": its simple numbers worked again, with a program of its own.
Paper sums only. Needs numpy and scipy.  python3 -I crab_numbers.py     (about a minute)
Light on a foam: each wall a capacitor (its area over the gap), each seam a coil (its length over the triangle between its three voxels).
Short waves fall behind: w^2 = k^2 (1 - b (k s)^2), with s the side of a cube that has one voxel's room."""
import itertools, math, time

import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.spatial import Voronoi

HBC, EV, C, ALPHA = 3.16152677e-26, 1.602176634e-19, 299792458.0, 1 / 137.035999      # J m, J, m/s
M, E, WIDE = 510998.95, 2.3e15, 3.5e-29                                                  # eV, eV, m
hbc = HBC / EV                                                                            # eV m
t0 = time.time()


def told(text, here, there=None):
    print(f"   {text}: {here}" + (f"   (thread: {there})" if there is not None else ""))


print("1. The Crab's electrons, textbook")
gam, B = E / M, 1.12e-8
rho = E / (C * B)
loss = 2 / 3 * 2.8179403e-15 * M * gam ** 4 / rho ** 2
told("times their own weight, and slower than soft light by", f"{gam:.2e}, {1 / (2 * gam ** 2):.2e}", "4.5e9, 2.5e-20")
told("the nebula's mean field (112 microgauss) hands on at most, eV a meter", f"{C * B:.2f}", 3.4)
told("radius of the circle, m", f"{rho:.2e}", "6.9e14")
told("light given off, eV a meter, square to the field and over all angles", f"{loss:.2f}, {loss * 2 / 3:.2f}", 0.56)
far = E / (loss * 2 / 3)
told("way until its energy is given off, m, months, handoffs at the widest voxel", f"{far:.1e}, {far / C / 86400 / 30.4:.1f}, {far / WIDE:.1e}", "4e15, five, 1e44")
told("motion, J", f"{E * EV:.2e}", "3.7e-4")
told("light it shakes off ends at, MeV", f"{1.5 * gam ** 3 * hbc / rho / 1e6:.1f}", 39)

print("2. How far light's short waves fall behind, b (nought: not at all)")


def light(edges, tris, k, n):
    """edges: (i, j, d vector, area); tris: three (edge number, sign), length, area of the triangle; returns the levels w^2 at wave k"""
    K = np.zeros((len(edges), len(edges)), complex)
    for legs, length, area in tris:
        v = np.zeros(len(edges), complex)
        for (e, sign, at) in legs:                                    # each leg sits at its own middle: phase of a plane wave
            v[e] += sign * np.exp(1j * (k @ at))
        K += length / area * np.outer(v.conj(), v)
    r = np.array([1 / math.sqrt(a / np.linalg.norm(d)) for _, _, d, a in edges])
    return np.linalg.eigvalsh(K * np.outer(r, r))


def lattice(points):
    """one voxel in the cell of a lattice: its walls, seams and triangles from the cell itself"""
    pts = np.array(points)
    v = Voronoi(pts)
    o = int(np.argmin((pts ** 2).sum(1)))
    walls, seams = {}, {}
    for (i, j), r in zip(v.ridge_points, v.ridge_vertices):
        if o in (i, j) and -1 not in r:
            j = j if i == o else i
            c = v.vertices[r]
            walls[j] = np.linalg.norm(np.cross(c - c[0], np.roll(c, -1, 0) - c[0]).sum(0)) / 2
            for a, b in zip(r, r[1:] + r[:1]):
                seams.setdefault(frozenset((a, b)), []).append(j)
    room = sum(a * np.linalg.norm(pts[j]) for j, a in walls.items()) / 6
    half = {tuple(np.round(pts[j], 9)): n for n, j in enumerate([j for j in walls if tuple(pts[j]) > (0, 0, 0)])}
    keys = list(half)
    edges = [(0, 0, np.array(q), walls[int(np.argmin(((pts - q) ** 2).sum(1)))]) for q in keys]

    def leg(p, q):
        d = tuple(np.round(q - p, 9))
        if d in half: return half[d], 1, (p + q) / 2
        return half[tuple(np.round(p - q, 9))], -1, (p + q) / 2
    tris = []
    for vs, (a, b) in seams.items():                                   # a seam of the middle voxel: three voxels, so a third of it is its own
        a_, b_ = sorted(vs)
        l = np.linalg.norm(v.vertices[a_] - v.vertices[b_])
        P, Q, R = np.zeros(3), pts[a], pts[b]
        tris.append(([leg(P, Q), leg(Q, R), leg(R, P)], l / 3, np.linalg.norm(np.cross(Q, R)) / 2))
    return edges, tris, room ** (1 / 3), len(walls), len(seams)


grid = np.array(list(itertools.product(range(-3, 4), repeat=3)), float)
bcc = np.vstack([grid, grid + .5]); fcc = np.vstack([grid] + [grid + np.array(x) for x in ((.5, .5, 0), (.5, 0, .5), (0, .5, .5))])
rng = np.random.default_rng(11)
for name, pts, there in (("Kelvin's foam", bcc, "0.0240, 0.0207 to 0.0289, circle 0.0278"), ("rhombic dodecahedra", fcc, "0.0236, 0.0131 to 0.0306, circle 0.0262")):
    pts = pts[np.linalg.norm(pts, axis=1) < 2.2]
    ed, tr, s, nw, ns = lattice(pts)
    def b_at(n, ks=.05):
        w = light(ed, tr, n * ks / s, 1); w = w[w > 1e-9 * ks ** 2 / s ** 2]
        w = np.sort(w)[:2] * s ** 2 / ks ** 2
        return (1 - w) / ks ** 2
    n = rng.normal(size=(400, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
    all_b = np.array([b_at(x) for x in n]); ax = np.array([b_at(np.array(x) / np.linalg.norm(x)) for x in ((1, 0, 0), (1, 1, 0), (1, 1, 1))])
    everything = np.vstack([all_b, ax])
    best = 9
    normals = [np.array(x) / np.linalg.norm(x) for x in ((1, 0, 0), (1, 1, 0), (1, 1, 1))] + list(n[:60])
    for z in normals:
        u = np.cross(z, [.3, .5, .81]); u /= np.linalg.norm(u); w = np.cross(z, u)
        best = min(best, max(b_at(math.cos(t) * u + math.sin(t) * w).max() for t in np.linspace(0, math.pi, 25)))
    told(f"{name} ({nw} walls, {ns} seams a voxel), mean, least and most, kindest circle", f"{all_b.mean():.4f}, {everything.min():.4f} to {everything.max():.4f}, {best:.4f}", there)


def thrown(n, rng, apart):
    L = n ** (1 / 3); p = []
    while len(p) < n:
        x = rng.random(3) * L
        if p and apart:
            d = np.array(p) - x; d -= L * np.round(d / L)
            if (d ** 2).sum(1).min() < apart ** 2: continue
        p.append(x)
    p = np.array(p); sh = np.array(list(itertools.product((0, -1, 1), repeat=3)), float) * L
    al = (p[None] + sh[:, None]).reshape(-1, 3)
    keep = ((al > -.9 * L) & (al < 1.9 * L)).all(1) if L < 5 else ((al > -4) & (al < L + 4)).all(1)
    who = np.tile(np.arange(n), 27)[keep]; al = al[keep]
    v = Voronoi(al); num, cap, seams = {}, [], {}
    def key(i, j):
        d = al[j] - al[i]; return who[i], who[j], tuple(np.round(d, 6))
    inside = lambda q: ((q >= 0) & (q < L)).all()
    area = {}
    for (i, j), r in zip(v.ridge_points, v.ridge_vertices):
        if -1 in r: continue
        if not (inside(al[i]) or inside(al[j])) and not any(inside(v.vertices[x]) for x in r): continue
        c = v.vertices[r]; a = np.linalg.norm(np.cross(c - c[0], np.roll(c, -1, 0) - c[0]).sum(0)) / 2
        k1, k2 = key(i, j), key(j, i)
        if k1 not in num and k2 not in num:
            num[k1] = len(cap); cap.append(a / np.linalg.norm(al[i] - al[j]))
        for x, y in zip(r, r[1:] + r[:1]): seams.setdefault(frozenset((x, y)), set()).update((i, j))
    K = np.zeros((len(cap), len(cap))); count = 0
    for vs, vox in seams.items():
        x, y = sorted(vs); mid = (v.vertices[x] + v.vertices[y]) / 2
        if not inside(mid) or len(vox) != 3: continue
        i, j, k = vox; l = np.linalg.norm(v.vertices[x] - v.vertices[y]); a = np.linalg.norm(np.cross(al[j] - al[i], al[k] - al[i])) / 2
        idx, sg = [], []
        for p_, q_ in ((i, j), (j, k), (k, i)):
            if key(p_, q_) in num: idx.append(num[key(p_, q_)]); sg.append(1)
            else: idx.append(num[key(q_, p_)]); sg.append(-1)
        for g, h in itertools.product(range(3), repeat=2): K[idx[g], idx[h]] += l / a * sg[g] * sg[h]
        count += 1
    r = 1 / np.sqrt(np.array(cap)); w = np.linalg.eigvalsh(K * np.outer(r, r))
    k2 = (2 * math.pi / L) ** 2; zero = (w < 1e-7).sum()
    return zero, len(cap) / n, count / n, (1 - w[zero:zero + 12].mean() / k2) / k2, k2


for name, apart, there in (("foams as they fell, points anywhere", 0, "0.0367 +- 0.0002"), ("foams as they fell, points kept 0.8 apart", .8, None)):
    out = []
    for n, reps in ((64, 12), (125, 10), (216, 8), (343, 5)):
        r = [thrown(n, rng, apart) for _ in range(reps)]
        assert all(x[0] == n + 2 for x in r), [x[0] for x in r]
        out.append((r[0][4], np.mean([x[3] for x in r]), np.std([x[3] for x in r]) / math.sqrt(reps), np.mean([x[1] for x in r]), np.mean([x[2] for x in r])))
    o = np.array(out); fit = np.polyfit(o[:, 0], o[:, 1], 1, w=1 / o[:, 2])
    told(f"{name}: {o[-1, 3]:.2f} walls and {o[-1, 4]:.2f} seams a voxel; b in boxes of 64, 125, 216, 343", ", ".join(f"{x:.4f} +- {y:.4f}" for x, y in o[:, 1:3]) + f"; drawn out to boxes without end {fit[1]:.4f}", there)
told("cubes by hand, along edge, face and body diagonal, mean; kindest circle", f"{1 / 12:.4f}, {1 / 24:.4f}, {1 / 36:.4f}, {.6 / 12:.4f}; {.5 / 12:.4f}", "0.0833, 0.0417, 0.0278, 0.0500; 0.0417")

print("3. What light alone leaves for any handoff: s = sqrt(27 (1 + T) / 4b) x m/E^2, with T how much more the electron lags than in the textbook")
s0 = hbc * M / E ** 2
cap = lambda b, T=1, e=E: math.sqrt(27 * (1 + T) / (4 * b)) * hbc * M / e ** 2
top = lambda s: E * math.sqrt(s / WIDE) / 1e12
told("m/E^2, m", f"{s0:.3e}", "1.906e-32")
told("foams as they fell: a perfect handoff and any handoff, m; on the widest voxel, TeV", f"{cap(.0367, 0):.2e}, {cap(.0367):.2e}; {top(cap(.0367, 0)):.0f}, {top(cap(.0367)):.0f}", "2.6e-31, 3.7e-31; 198, 235")
bs = {"cubes": .0417, "Kelvin's foam": .0278, "rhombic dodecahedra": .0262, "Weaire and Phelan's foam": .0234, "four ports": .1042, "in the walls, Weaire and Phelan": .0093}
told("over all nets, any handoff, m", ", ".join(f"{k} {cap(b):.2e}" for k, b in bs.items()), "3.4, 4.2, 4.3, 4.6, 2.2, 7.3 e-31")
told("times finer than the widest voxel", f"{WIDE / cap(.0367):.0f} ({WIDE / cap(.0093):.0f} to {WIDE / cap(.1042):.0f})", "96 (48 to 161)")
told("the kindest reading, 1.03 PeV and b = 0.0093, m, and how many times under the widest", f"{cap(.0093, 1, 1.03e15):.2e}, {WIDE / cap(.0093, 1, 1.03e15):.1f}", "3.6e-30, 9.7")
told("for the widest voxel b would have to be under, too large by", f"{13.5 * (s0 / WIDE) ** 2:.2e}, {.0367 / (13.5 * (s0 / WIDE) ** 2):.0f}", "4.0e-6, 9,200")
# a search over all laws on a grid of energies: is there any g(k) that keeps pace and sheds no light? k in units of the top energy, energies in m^2/2E, y = b s^2 E^4 / m^2
k = np.linspace(.02, 1, 90)
def possible(y, T):
    A, u = [], []
    for i in range(len(k) - 1):
        row = np.zeros(len(k)); row[i], row[i + 1] = 1, -1                                   # lags by at most T
        A.append(row); u.append(T * (1 / k[i] - 1 / k[i + 1])); A.append(-row); u.append(1 / k[i] - 1 / k[i + 1])   # and doesn't outrun light
    for i in range(len(k)):
        for j in range(i):
            row = np.zeros(len(k)); row[i], row[j] = 1, -1
            A.append(row); u.append((1 / k[j] - 1 / k[i]) - y * (k[i] - k[j]) ** 3)          # sheds no light with the share k_i - k_j
    A, u = np.array(A), np.array(u)
    r = linprog(np.zeros(len(k)), A_ub=A, b_ub=u, bounds=[(None, None)] * len(k), method="highs")
    return r.status == 0
for T in (0, 1):
    lo, hi = 1, 40
    while hi / lo > 1.0005:
        mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if possible(mid, T) else (lo, mid)
    told(f"a search over all laws, T = {T}: b s^2 E^4/m^2 may be up to", f"{lo:.3f}, by the formula {27 * (1 + T) / 4:.3f}")

print("4. How sharp the top is: a perfect handoff over its top by so much sheds one hard quantum in ... m, with this share of its energy")
def shed(over):
    A = 27 / 4 * over ** 4; e = E * over                                                      # b s^2 E^4/m^2 at that energy
    f = lambda x: max(0., A * x * x * (1 - x) - 1) and ((A * x * x * (1 - x) - 1) * (1 + (1 - x) ** 2) + x * x) / (1 - x)
    r = np.roots([-A, A, 0, -1]); r = np.sort(r[(abs(r.imag) < 1e-9) & (r.real > 0) & (r.real < 1)].real)
    I = quad(f, r[0], r[1])[0]; X = quad(lambda x: x * f(x), r[0], r[1])[0] / I
    return 1 / (ALPHA * M ** 2 / (2 * e) * I / hbc), X
for over, there in ((1.01, "2.2, 0.68"), (1.03, "1.1, 0.69"), (1.1, "0.44, 0.71"), (1.3, "0.14, 0.73"), (2, "0.03, 0.73")):
    a, b = shed(over); told(f"{100 * over - 100:.0f} per cent", f"{a:.2f}, {b:.2f}", there)
told("a tenth over: motion and what goes out, J", f"{1.1 * E * EV:.2e}, {shed(1.1)[1] * 1.1 * E * EV:.1e}", "4.1e-4, 2.9e-4")

print("5. The rest")
told("light of 1.5 PeV on the widest voxel falls behind by", f"{.0367 * (1.5e15 * WIDE / hbc) ** 2 / 2:.1e}", "1.3e-15")
told("the simplest hop by its pull of 1.01 alone, m; top on the widest voxel, TeV", f"{s0 / 1.01:.2e}, {top(s0 / 1.01):.0f}", "1.9e-32, 53")
told("with 2.4e-32, 2.6e-32, 17e-32 and 24e-32 m, TeV", ", ".join(f"{top(x):.0f}" for x in (2.4e-32, 2.6e-32, 17e-32, 24e-32)), "60, 62, 161, 189 to 190")
g = lambda tev: 1.5 * (tev * 1e12 / M) ** 3 * hbc / (tev * 1e12 / (C * B)) / 1e6
told("light shaken off at 198 TeV ends at, MeV; the flare of 375 MeV takes the mean field times", f"{g(198):.2f}, {375 / g(198):.0f}", "0.29, 1,300")
x = WIDE / cap(.0367)
told("joules a voxel at 3.65e-31 m", f"times {x:.0f}: a beat {HBC / WIDE:.0f} J becomes {HBC / WIDE * x:.2e}, light's noise 10,200 J {10200 * x:.1e}, a held count's 10 to 18 J {10 * x:.0f} to {18 * x:.0f}, a corner's 285 to 375 J {285 * x:.0f} to {375 * x:.0f}", "903 to 8.7e4, 9.8e5, 1,000 to 1,700")
print(f"   ({time.time() - t0:.0f} s)")
