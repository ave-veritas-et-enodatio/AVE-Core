"""How much the boundary may differ, patch by patch, from published measurements. Arithmetic only.
Light: a patch width a counts against a sharp picture only if the light is turned at all on its way (optical depth above one) and the turning is more than
the picture's sharpness. Electron: random differences of the bend from voxel to voxel against the time a stored beam lives."""
import sys, json, numpy as np
hc, ly, pi = 1.973269804e-7, 9.4607e15, np.pi; sec = pi / 180 / 3600; pc = 3.0857e16
# name, wave number 1/m, way in m, sharpness in radians (light-travel ways from the redshifts, rounded)
SEEN = [("light of 1.12 PeV from the Crab", 1.12e15 / hc, 2000 * pc, .25 * pi / 180), ("gamma rays of 100 GeV, PKS 1424+240", 1e11 / hc, 5.8e9 * ly, .17 * pi / 180), ("X-rays of 1 keV, PKS 0637-752", 1e3 / hc, 6.1e9 * ly, .42 * sec), ("visible light, the same jet", 2 * pi / 5.5e-7, 6.1e9 * ly, .3 * sec), ("infrared light, 3C 273", 2 * pi / 2.2e-6, 2.0e9 * ly, 3e-3 * sec), ("radio waves of 1.3 mm, 3C 279", 2 * pi / 1.3e-3, 5.3e9 * ly, 20e-6 * sec)]
def light(a, k, L, th):
    small = np.sqrt(6 * pi / (4 * a ** 3 * k ** 4 * L)); big = np.maximum(1 / (k * np.sqrt(a * L)), th * np.sqrt(a / L)); return np.where(k * a < 1.0, np.maximum(small, 0), big)
a = np.logspace(np.log10(5e-28), 8, 1500); each = {n: light(a, k, L, th) for n, k, L, th in SEEN}; best = np.min(list(each.values()), axis=0); m = (a >= 1e-22) & (a <= 1e7); one = float(light(np.array([5e-28]), SEEN[0][1], SEEN[0][2], SEEN[0][3])[0])
w = lambda E, hours: (E / hc, hours * 3600 * 2.998e8); k, way = w(94.5e9, 34); eps = lambda a, k, way: float(np.sqrt(2 * pi / (a ** 3 * k ** 2 * way)) / 1.5 * a / 2); e = eps(5e-28, k, way); own = 2.5e-28 / (1.5 * 3.8615926796e-13); N = (3.8615926796e-13 / 5e-28) ** 3
out = dict(one_voxel=one, worst=float(best[m].max()), worst_at=float(a[m][best[m].argmax()]), leader=[(n, float(a[np.min(np.nonzero(v == best))]), float(a[np.max(np.nonzero(v == best))])) for n, v in each.items() if (v == best).any()], k=k, way=way, bend=e, own=own, ratio=e / own, averaged=e / own / np.sqrt(N), voxels=N, spacing=2 * (5e-15 + 2.45e-20), a=a[::10].tolist(), best=best[::10].tolist())
json.dump(out, open(sys.argv[1], "w"), indent=1); print({k: v for k, v in out.items() if k not in ("a", "best")})
