"""Fifth set of checks, on the sponge made of Volume 9's srs net and its mirror image.
 1. How far the flat walls between the two nets lie from the smooth gyroid sin x cos y + sin y cos z + sin z cos x = 0
 2. Whether light's two hands run alike: one net alone, and the net with its mirror image
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import foam_waves as fw

rng = np.random.default_rng(5)
srs, _, bond = fw.net("srs")
mir = (-srs) % 1


def gyroid(p):
    x, y, z = 2 * np.pi * np.asarray(p).T
    s, c = np.sin, np.cos
    f = s(x) * c(y) + s(y) * c(z) + s(z) * c(x)
    g = 2 * np.pi * np.array([c(x) * c(y) - s(z) * s(x), c(y) * c(z) - s(x) * s(y), c(z) * c(x) - s(y) * s(z)])
    return f, np.linalg.norm(g, axis=0)


print("gyroid's function at the nodes: srs", np.unique(np.round(gyroid(srs)[0], 6)), " mirror image", np.unique(np.round(gyroid(mir)[0], 6)))
p = np.concatenate([srs, mir])
sg = np.array([1] * 8 + [-1] * 8)
f = fw.Foam(p + 0.0 + 1e-6 * rng.standard_normal(p.shape), [1, 1, 1])
seam = [[] for _ in range(f.ns)]
for t, s, _, sh in f.tet_tri:
    seam[s].append(f.corner_pos[t] - np.array(sh) * f.box)
walls = [[] for _ in range(f.nw)]
for s, w, _, sh in f.tri_edge:
    walls[w].append([x - np.array(sh) * f.box for x in seam[s]])
pts, wt = [], []
for (a, b), segs in zip(f.edges, walls):
    if sg[a[0]] == sg[b[0]]:
        continue
    c = np.mean([x for sgm in segs for x in sgm], axis=0)
    for u, v in segs:
        ar = 0.5 * np.linalg.norm(np.cross(u - c, v - c))
        r = rng.random((40, 2))
        r[r.sum(1) > 1] = 1 - r[r.sum(1) > 1]
        pts.append(c + r[:, :1] * (u - c) + r[:, 1:] * (v - c))
        wt.append(np.full(40, ar / 40))
pts, wt = np.concatenate(pts), np.concatenate(wt)
fv, gr = gyroid(pts)
dist = np.abs(fv) / gr
g3 = rng.random((4_000_000, 3))
fg, gg = gyroid(g3)
own = gg[np.abs(fg) < 0.05].sum() / len(g3) / 0.1  # area of the smooth level surface, by counting
print(f"walls between the two nets: area {wt.sum():.4f} a cube (smooth gyroid {own:.3f}), distance from the smooth gyroid "
      f"rms {np.sqrt((wt * dist**2).sum() / wt.sum()) / bond:.3f}, most {dist.max() / bond:.3f} of a bond")

print("\nlight's two hands, relative difference of speed, capacitor on each wall (area over gap), coil round each seam")
n = np.array([.3, .5, .81]); n = n / np.linalg.norm(n)
for name, seeds, scale in (("srs alone", srs, None), ("srs with its mirror image", p, None),
                           ("the same, walls inside the plus side 1.5 times the capacity", p, 1.5)):
    fo = fw.Foam(seeds + 1e-6 * rng.standard_normal(seeds.shape), [1, 1, 1])
    g = fo.geometry()
    C, il = g["wall_area"] / g["dist"], g["seam_len"] / g["tri_area"]
    if scale:
        C = C * np.array([scale if sg[a[0]] == 1 and sg[b[0]] == 1 else 1 for a, b in fo.edges])
    row = []
    for q in (0.4, 0.2, 0.1):
        d1 = fo.d(q * n)[1]
        x = np.sqrt(il)[:, None] * d1 / np.sqrt(C)[None, :]
        w = np.linalg.eigvalsh(x.conj().T @ x)
        w = np.sqrt(w[w > 1e-9 * w[-1]][:2])
        row.append((w[1] - w[0]) / w.mean())
    print(f"   {name:62s}", " ".join(f"{r:.2e}" for r in row), " at 0.4, 0.2, 0.1 radian a cube")
