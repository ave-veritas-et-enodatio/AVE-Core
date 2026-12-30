"""The foam swaps thread's own lp_cover.py, run twice: as it is, and without its first two lines in table(), which send the net whose every step
trades to the table of section 9PG. Without them its own general rule for the other two nets is used for that net as well."""
import sys, re, time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
root = Path("/home/user/work/theirs"); sys.path[:0] = [str(root / "lopsided"), str(root / "joint")]
src = (root / "lopsided" / "lp_cover.py").read_text().split('if __name__ == "__main__":')[0]
cut = "    if trade == (1, 1):\n        return pl.table(price, walk=(0., 0.), tie=(1., 1.), cut=1., minus=sign)\n"
assert src.count(cut) == 1
A, B = {"__name__": "a"}, {"__name__": "b"}
exec(compile(src, "as it is", "exec"), A); exec(compile(src.replace(cut, ""), "without the shortcut", "exec"), B)
lp = A["lp"]; net = lp.Net("kelvin", 2); pl, n, fold = net.places, 24, net.fold; M = A["mirror"](net.x, net.z)
D = np.diag(np.r_[np.ones(48), -np.ones(48)]); ways = [np.array(v) / np.linalg.norm(v) for v in ((1, 0, 0), (1, 1, 0), (1, 1, 1), (.3, .5, -.8))]
for name, S in (("as it is", A), ("without the shortcut", B)):
    for sign in (1, -1):
        f = fold(S["table"](pl, 0., sign, (1, 1))); H = f.at(); k = np.array([.3, -.2, .5])
        X = S["turned"](n, sign, (1, 1)); turned = np.abs(X @ f.at(-k).conj() @ X.T + f.at(k)).max(); mir = np.abs(M @ f.at(-k) @ M.conj().T - f.at(k)).max()
        level = lambda p: np.linalg.eigvalsh(H + p * D)[48]
        grid = np.arange(0, 6.001, .02); w = [level(p) for p in grid]; said = []
        for i in range(1, len(grid) - 1):
            if w[i] < min(w[i - 1], w[i + 1]):
                d = minimize_scalar(level, bounds=(grid[i - 1], grid[i + 1]), method="bounded", options={"xatol": 1e-10})
                if d.fun < .6:
                    e = np.linalg.eigvalsh(H + d.x * D); q = int((abs(abs(e) - d.fun) < 1e-6).sum()); t = f"{d.x:.3f}: {d.fun:.4f}, {q} levels"
                    if d.fun < 1e-6:
                        v = [np.sort(np.linalg.eigvalsh(f.at(1e-3 * u) + d.x * D))[48:48 + q // 2] / 1e-3 for u in ways]; t += f", speeds {np.min(v):.4f} to {np.max(v):.4f}"
                    said.append(t)
        print(f"{name}, minus ends {'as plus ends' if sign == 1 else 'with an extra minus'}: line turned round misses by {turned:.0e}, mirror by {mir:.0e}; dips (price: weight): " + "; ".join(said))
