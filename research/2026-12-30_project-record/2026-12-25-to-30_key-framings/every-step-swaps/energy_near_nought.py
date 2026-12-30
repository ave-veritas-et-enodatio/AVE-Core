"""Both codes, the net whose every step swaps a line's two wires, places of a cut on its way in the other wire: how the energy grows near the prices where the weight is nought.
Divided by the momentum q it still falls with q, so the energy goes with q squared and no wave there runs at a speed of its own."""
import sys, numpy as np
from pathlib import Path
from scipy.optimize import minimize_scalar
sys.path.insert(0, "/home/user/work/shared")
import where_the_minus_sits as w
root = Path("/home/user/work/theirs"); sys.path[:0] = [str(root / "lopsided"), str(root / "joint")]
src = (root / "lopsided" / "lp_cover.py").read_text().split('if __name__ == "__main__":')[0]
cut = "    if trade == (1, 1):\n        return pl.table(price, walk=(0., 0.), tie=(1., 1.), cut=1., minus=sign)\n"
B = {"__name__": "b"}; exec(compile(src.replace(cut, ""), "without", "exec"), B)
lp = B["lp"]; net = lp.Net("kelvin", 2); D = np.diag(np.r_[np.ones(48), -np.ones(48)])
f = net.fold(B["table"](net.places, 0., -1, (1, 1))); H = f.at()
side = np.abs(net.places.wd).max(); print("their cube side", side, " mine 4? ratio of units", 4 / side, "wd lengths", np.unique(np.round(np.linalg.norm(net.places.wd, axis=1), 4)))
mine = w.parts(1, 1, -1); H0 = w.at(mine, np.zeros(3))
print("my ways", np.unique(np.round(np.linalg.norm(mine[0], axis=1), 4)))
for name, h, at in (("theirs", H, lambda k: f.at(k)), ("mine", H0, lambda k: w.at(mine, k))):
    lev = lambda p: np.linalg.eigvalsh(h + p * D)[48]
    for lo, hi in ((.0, .06), (.83, .86), (2.59, 2.62), (3.42, 3.44)):
        r = minimize_scalar(lev, bounds=(lo, hi), method="bounded", options={"xatol": 1e-13})
        out = []
        for q in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3):
            q2 = q * (side / 4 if name == "mine" else 1)
            row = []
            for u in ([1, 0, 0], [1, 1, 1], [.3, .5, -.8]):
                u = np.array(u) / np.linalg.norm(u); e = np.linalg.eigvalsh(at(q2 * u) + r.x * D); e = np.sort(e[e > 0])[:2]; row.append(e / q)
            out.append(" ".join(f"{x[0]:.5f}/{x[1]:.5f}" for x in row))
        print(name, f"price {r.x:.6f} rest {r.fun:.1e}"); [print("     q", q, o) for q, o in zip((1e-1, 3e-2, 1e-2, 3e-3, 1e-3), out)]
