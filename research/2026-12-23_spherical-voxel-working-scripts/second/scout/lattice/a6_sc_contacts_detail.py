import itertools
import numpy as np
from a_sc_staggered import sites, idx, E, eta, bloch_from_hops, k0
from a4_sc_contacts_only import build, gap, dimer
from a5_sc_contacts_small import minima_near
rng = np.random.default_rng(5)
for t in range(4):
    d, th = dimer(2, 0.05), 0.01 * rng.normal(size=24)
    hops = build(d, th)
    m = minima_near(hops, R=0.12, n=17)
    print(f"draw {t}: {len(m)} local minima")
    for v, dk in m:
        ev = np.sort(np.abs(np.linalg.eigvalsh(bloch_from_hops(hops, k0 + dk))))
        print("   at dk =", np.round(dk, 5), " |E| sorted:", np.round(ev, 6))
