# How many crooked corners keep two ports in step if a seam is a wire only over its last bit?  By hand, an electron that's dear to make.
# usage: python3 -I last_bit.py <folder with handoff_numbers.py>
import sys, math, time, numpy as np
t0 = time.time()
src = open(sys.argv[1] + "/handoff_numbers.py").read().split("rng = np.random.default_rng(20261227)")[0]
ns = {}; exec(src, ns); foam = ns["foam"]
rng = np.random.default_rng(571); LONG = 2 ** (1 / 3) * math.sqrt(2) / 4                  # Kelvin's seam, for scale
fs = []
for b in range(4):
    f = foam(216, rng); nb = f["room"][f["other"]]
    g = .5 * f["w"] / np.sqrt(f["room"][:, None] * nb) / (.5 * 6 * 2 ** (2 / 3) * math.sqrt(2) / 4); fs.append((g, f["d"], f["l"]))
g, d, l = (np.concatenate(x) for x in zip(*fs)); n = len(g); mid = np.median(l)
print(f"{n} corners, a seam's length in the middle {mid:.3f} voxel distances; shorter than a tenth of that: {100*(l < .1*mid).mean():.1f} seams in 100, a hundredth: {100*(l < .01*mid).mean():.2f}")
i, j = np.triu_indices(4, 1)
for cut in (None, 1, .5, .3, .1, .03, .01, .001):
    t = .75 * g * (1 if cut is None else np.maximum(1, cut * mid / np.maximum(l, 1e-12)))
    cosine = (d[:, i] * d[:, j]).sum(2); out = []
    for kinds in (1, 2, 24):
        br = (4 * kinds - 1) * (g[:, i] * g[:, j]) ** 2 - 2 * g[:, i] * t[:, i] * g[:, j] * t[:, j] * cosine
        out.append(100 * (br.min(1) < 0).mean())
    P = (np.einsum("nf,nfc->nc", g * t, d) ** 2).sum(1); R = ((g * t) ** 2).sum(1); s = g ** 2; Q = (s.sum(1) ** 2 - (s ** 2).sum(1)) / 2
    print(f"wire {'nowhere' if cut is None else f'from {cut} of the middle length down'}: corners with two ports that would rather stay in step {out[0]:.2f} in 100 (1 kind), {out[1]:.2f} (2), {out[2]:.2f} (24); positron the other way {100*(2*P >= R).mean():.2f}, sharing by (+--) {100*(P >= 2*Q).mean():.2f}")
print(f"[{time.time()-t0:.0f} s]")
