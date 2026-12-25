"""Added after, for the ledger and the text: light's rest noise with equal steps and without, what a
parting of 0.93 per cent would do, and the mean over the six strewn foams."""
import glob
import json

import numpy as np

n = 96
q = 2 * np.pi * (np.arange(n) + 0.5) / n
k2 = sum(4 * np.sin(x / 2) ** 2 for x in np.meshgrid(q, q, q, indexing="ij"))
print(f"light's rest noise, two swings: {np.sqrt(k2).mean():.3f} beats a voxel with time running on smoothly, "
      f"{(2 * np.arcsinh(np.sqrt(k2) / 2)).mean():.3f} with equal steps")
print(f"light faster by 0.93 per cent: above {2 * 0.510999 / np.sqrt(1 - (1 - 0.0093) ** 2):.2f} MeV it falls apart into pairs")
for gap in ("0", "0.8"):
    d = [json.load(open(f)) for f in sorted(glob.glob(f"sy_strewn_8_{gap}*_?.json")) if f"_{gap}_" in f or f"_{gap}.0_" in f]
    many = sum(x["many"] for x in d)
    print(f"no two nearer than {gap}: {len(d)} foams, a voxel lasts {np.mean([x['lasts'] for x in d]):.3f} beat times, swaps a beat {np.mean([x['swaps'] for x in d]):.2f}, "
          f"walls widen at {np.mean([x['wide'][2] for x in d]):.2f}, under 0.04 {sum(x['slow'] * x['many'] for x in d) / many:.1e} of {many}, under light's speed "
          f"{np.mean([x['below_light'] for x in d]):.3f}, largest miss {max(x['miss'] for x in d):.1e}")
from math import gamma, pi

exact = 2**5 * pi**1.5 / (4**2 * 5) * gamma(8.5) / gamma(8) * (gamma(3) / gamma(2.5)) ** 4
got = [json.load(open(f)) for f in sorted(glob.glob("sy_strewn_8_0.0_?.json"))]
print("corners for each point, strewn anyhow:", " ".join(f"{x['corners'] / x['N']:.2f}" for x in got), f"| in print {exact:.3f} = 286/9")
for gap in ("0.0", "0.8"):
    d = [json.load(open(f)) for f in sorted(glob.glob(f"sy_strewn_8_{gap}_?.json"))]
    s = np.mean([x["corners"] / x["N"] for x in d])
    # a box that repeats: places - edges + faces - blocks + corners = 0, blocks = 5/2 corners,
    # and 2 edges - 3 faces + 4 blocks - 5 corners = 0 (counts of the net between the points)
    edges = np.linalg.solve([[1, -1], [2, -3]], [1 - 2.5 * s + s, 5 * s - 4 * 2.5 * s])[0]
    print(f"no two nearer than {gap}: {sum(x['corners'] for x in d)} corners in all, {s:.2f} for each point, so a flash touches {2 * edges:.1f} others")
