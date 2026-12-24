"""The pull that is needed, and what charge does by itself to first order. Lengths are wave lengths over 2 pi, in metres."""
import json, sys, numpy as np
hc = 1.973269804e-7; L = hc / 2.31e15; start, limit = 0.2, 2.45e-20; Planck = 1.616255e-35; out = dict(length=L)
out["need"] = {n: dict(voxel=a, factors=float(np.log(L / a)), pull=float(np.log(start / limit) / np.log(L / a))) for n, a in (("ceiling", 1.1e-31), ("Planck", Planck), ("old", 5e-28))}
out["stretch"] = {str(p): float(np.log(start / limit) / p) for p in (0.3, 1.0, 1.5, 2.0, 2.5, 4.0)}; out["room"] = float(np.log(1e-20 / Planck)); out["room_PeV"] = float(np.log(L / Planck))
rows = []
for a in (Planck, 1e-34, 1e-33, 1e-32, 1.1e-31):
    l = np.log(L / a)
    for N in range(1, 101):
        for g in (0.01, 0.03, 0.1, 0.3, 1.0): x = 1 + 2 * N * g * l / (3 * np.pi); rows.append((float(x ** ((2 + N) / N)), a, N, g, float(g / x)))
rows.sort(reverse=True); out["most"] = rows[0]; ok = [r for r in rows if r[4] >= 1 / 137.036]; out["most_with_enough_charge_left"] = ok[0]; out["one_kind"] = [r for r in rows if r[2] == 1 and r[3] == 1.0]
print(json.dumps(out, indent=1)); json.dump(out, open(sys.argv[1], "w"))
