import sys
import numpy as np
import scipy.sparse as sp
from mk import Piece
rng = np.random.default_rng(3)
for name in sys.argv[1].split(","):
    for make in "ABC":
        p = Piece(name, make).build(2)
        for trial in range(3):
            t = rng.uniform(.5, 1.5, len(p.walls)); g = np.zeros(len(p.seams))
            s = np.concatenate([g, t])
            lev = lambda mi: np.linalg.eigvalsh(sp.csr_matrix((-p.D * s[p.L] * (p.S if mi else 1), (p.R, p.C)), shape=(p.size,) * 2).toarray())
            a, b = lev(False), lev(True)
            same = np.max(np.abs(np.sort(a) - np.sort(b)))
            print(name, make, "steps at random, no ring moves: lowest", np.round(a[:6], 5), "| extra minus", np.round(b[:6], 5), flush=True)
