"""Counts the joins at the first few separations in the doubled cells (static geometry only; no line of the test note is worked)."""
import os, sys, json, itertools
import numpy as np
CP, SRC, LINK = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = [sys.argv[0], CP, SRC, os.devnull]
exec(compile(open(LINK).read().split("# ---- simple cubic")[0], "link_definitions", "exec"), globals())
for name, bits in (("simple cubic", (1, 1, 1)), ("diamond", (1, 1, 1, 1))):
    net2, offs, sign, nk, L = lay_sign(nets[name], bits)
    ds = set()
    for s in range(1):
        for b in range(net2.n):
            for T in itertools.product(range(-3, 4), repeat=3):
                v = net2.B[b] + np.array(T) @ net2.A - net2.B[s]; r = round(float(np.linalg.norm(v)), 6)
                if 1e-6 < r < 2.3: ds.add(r)
    print(name, "spheres", net2.n, "contacts", len(net2.edges), "separations", sorted(ds))
    for dist in sorted(ds)[:4]:
        sp = second_pairs(net2, dist); col = lambda s: (int(round(net2.B[s].sum())) % 2) if name == "simple cubic" else s % 2
        print("   at", dist, "joins", len(sp), "joining unlike colours", sum(col(s) != col(b) for (s, b, Tv, vv) in sp), "self joins", sum(s == b for (s, b, Tv, vv) in sp))
