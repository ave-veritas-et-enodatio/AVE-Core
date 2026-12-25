"""Light held on the boundary and the electron's sea, on the shapes a stiff boundary takes off level. Line Q539.

Rates are in the wave's own speed on the boundary over the voxel radius. Light held on the boundary has half a quantum for each
plain wave on it. The electron's half-full sea counts each of its rates once, with a minus sign.

Usage: tm_waves.py <light or sea> <grid> <m> <share off level> <want> [part of]
4 <m>^3 is the number of phases and <want> the number of waves asked for at each. Writes <arguments>.json in the current folder."""
import json, sys
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from tm_shake import film, places


def waves(kind, grid, m, off, want, part=0, of=1):
    s = film(grid, off)[0].film; f = s.f
    q = sp.diags(1 / np.sqrt(f.mass))
    start = np.cos(3 * s.x @ s.B[0] + 1) + np.sin(5 * s.x @ s.B[1]) + .3 + 0j
    rows = []
    for k, times in places(m)[part::of]:
        A = (q @ s.flat(k) @ q).tocsc() if kind == "light" else f.squared(k)
        e = np.sort(eigsh(A, want, sigma=-.02, v0=start, tol=1e-9, return_eigenvectors=False)) * s.R ** 2
        rows.append({"times": times, "squares": np.clip(e, 0, None).tolist()})
    return dict(kind=kind, grid=grid, points=int(f.n), off=off, m=m, surface=s.area / 2 / s.R ** 2, rows=rows)


if __name__ == "__main__":
    args = sys.argv[1:]
    values = [a if a.isalpha() else float(a) if "." in a else int(a) for a in args]
    json.dump(waves(*values), open("waves_" + "_".join(args) + ".json", "w"))
    print("waves", *args)
