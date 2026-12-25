"""How far the known forces' jitter throws the balance of each sort of row, to first order with moving light, against what the row can take. Added after.

The miss is the joint that light makes between the two halves of a row with an odd number of waves, over what the store would join; ../openlanes/ol_loop.py.
What a row can take: with a = 0.9 S the favored hand's step and b = 0.9 S / R the other's, both of one sign, 2 (a b)^(1/2) for the full loss and a + b for a
light half at all; with b of the other sign nothing for the full loss and a - |b| for a light half. ../openlanes/ol_window.py had other steps there.
Writes out/miss.json."""
import json, math, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "openlanes")]
from br_jitter import HALVES                                 # noqa: E402
from br_loads import inside                                  # noqa: E402
from oh_load import parts                                    # noqa: E402
from ol_loop import halves, loop                             # noqa: E402

ROWS = {"wound": (1., 2.05, 1.232), "plain": (1., 2.447, 1.236), "ports": (1., 2.556, 1.52), "ports, steps of 0.75": (.75, 2.691, 1.4565)}
ROWS |= {f"trial, steps of {s:g}": (s, r, t) for s, r, t in ((.25, 3.575, 1.3395), (.5, 2.778, 1.3333), (.75, 2.373, 1.3184), (1., 2.099, 1.293), (2., 1.482, 1.132))}

if __name__ == "__main__":
    out = {}
    for name, (s, r, t) in ROWS.items():
        kw, shift = inside(s, r, t, name.split(",")[0]), []
        for N in (5, 7):
            T = parts(N, gap=False, **{k: y for k, y in kw.items() if k != "j"})
            o, i, _ = halves(T, N)
            shift.append(loop(kw, N, 6)["together"] / (np.trace(o.conj().T @ np.kron(np.eye(2 * N), np.diag([1, 1, -1, -1])) @ i) / 2).real)
        a, b, even = .9 * s, .9 * s / r, name.split(",")[0] in ("plain", "ports")
        out[name] = {"miss for strength one, 5 and 7 waves": shift, "miss": {k: abs(shift[1]) * x for k, x in HALVES.items()},
                     "most for the full loss": 2 * math.sqrt(a * b) if even else 0., "most for a light half": a + b if even else a - b}
        print(name, {k: [round(y, 3) for y in v] if isinstance(v, list) else {i: round(y, 3) for i, y in v.items()} if isinstance(v, dict) else round(v, 3) for k, v in out[name].items()}, flush=True)
    json.dump(out, open(os.path.join(HERE, "out", "miss.json"), "w"), indent=1)
