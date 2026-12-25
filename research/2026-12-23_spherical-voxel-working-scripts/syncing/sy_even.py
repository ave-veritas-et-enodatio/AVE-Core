"""Q2022 to Q2024. The sum in which a step in time counts like a step in space, on the plain net with
six neighbors, read as an ordinary net in ordinary time.

From one tick to the next the sum multiplies with a table T. For light it is one spring for each wave
and direction of swing, for the electron of two halves (with Wilson's tie, strength one) four numbers
for each wave. H = -log T is then the energy of an ordinary net, if every number in T is above nought.
Units: the spacing, and light's time for it.
"""
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def light(k):
    """Rate w of a wave, and the two weights of its energy, m (lines squared) and f (flux squared)."""
    k2 = (4 * np.sin(k / 2) ** 2).sum(-1)
    # x and p after one tick, T = exp(-V/2) exp(-K) exp(-V/2): the trace of the map is 2 + k2
    w = np.arccosh(1 + k2 / 2)
    with np.errstate(invalid="ignore", divide="ignore"):
        m = np.where(k2 > 0, w / np.sinh(w), 1.0)
    return w, m, w * np.sinh(w)


def tick(k, mass=0.0):
    """The electron's table from one tick to the next, 4 x 4 for each wave."""
    s = np.einsum("...i,iab->...ab", np.sin(k), S)
    B = 1 + mass + (1 - np.cos(k)).sum(-1)[..., None, None]
    one = np.broadcast_to(np.eye(2), s.shape)
    return np.concatenate([np.concatenate([one / B, -s / B], -1),
                           np.concatenate([-s / B, B * one + s @ s / B], -1)], -2)


def energy(k, mass=0.0):
    e, v = np.linalg.eigh(tick(k, mass))
    return e, -np.einsum("...ab,...b,...cb->...ac", v, np.log(e), v.conj())


out = {}
n = 24
q = 2 * np.pi * np.arange(n) / n
K = np.stack(np.meshgrid(q, q, q, indexing="ij"), -1)
e, _ = energy(K)
w, _, _ = light(K)
print(f"{n}^3 waves: the electron's table has numbers from {e.min():.4f} to {e.max():.3f}, all above nought: {bool((e > 0).all())}; "
      f"light's rates from {w.min():.3f} to {w.max():.3f}, all real: {bool(np.isfinite(w).all())}")
pair = np.abs(np.log(e[..., :2]).sum(-1) + np.log(e[..., 2:]).sum(-1)).max()
print(f"   levels come as +E and -E to {pair:.1e}, twice each for the two spins to {np.abs(np.log(e[..., 3] / e[..., 2])).max():.1e}")
rng = np.random.default_rng(1)
for size in (1e-3, 1e-2):
    d = rng.normal(size=(200, 3))
    d *= size / np.linalg.norm(d, axis=1)[:, None]
    E = np.log(energy(d)[0][:, 3])
    print(f"   at a wave number of {size}, 200 directions: electron over light {np.abs(E / light(d)[0] - 1).max():.1e} off one, "
          f"light over the wave number {np.abs(light(d)[0] / size - 1).max():.1e} off one")
    out[f"parting at {size}"] = np.abs(E / light(d)[0] - 1).max()

# how far the hops reach
n = 64
q = 2 * np.pi * np.arange(n) / n
rows = {}
k = np.stack(np.meshgrid(q, q, q, indexing="ij"), -1)
_, H = energy(k)
reach = np.sqrt((np.abs(np.fft.ifftn(H, axes=(0, 1, 2))) ** 2).sum((-1, -2)) / 4)
_, m, f = light(k)
rows["electron"] = reach[:9, 0, 0]
rows["light, lines"] = np.abs(np.fft.ifftn(m))[:9, 0, 0]
rows["light, flux"] = np.abs(np.fft.ifftn(f))[:9, 0, 0]
for name, r in rows.items():
    print(f"{name}: strength by distance along an axis", " ".join(f"{x:.2e}" for x in r), "| factor for each further spacing",
          " ".join(f"{a / b:.2f}" for a, b in zip(r[1:-1], r[2:])))
r = reach.ravel()
near = np.zeros_like(reach, bool)
for i in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)):
    near[i] = True
print(f"   of the electron's hops, by the sum of their squares, {(reach[near] ** 2).sum() / (reach ** 2).sum():.4f} reach no further than the next voxel")
out["reach"] = {a: b.tolist() for a, b in rows.items()}

# the state of rest
for name, fn in (("light", lambda x: light(x)[0]), ("electron", lambda x: np.log(energy(x)[0][..., 3]))):
    row = []
    for size in (0.05, 0.1):
        row.append([(fn(size * np.array([d]) / np.linalg.norm(d))[0] / size - 1) / size**2 for d in ((1., 0, 0), (1., 1, 0), (1., 1, 1))])
    print(f"{name}: rate over wave number, less one, over the wave number squared, along an edge, a face's and the body's diagonal: "
          f"at 0.05 {np.round(row[0], 4)}, at 0.1 {np.round(row[1], 4)}")
    out["second power " + name] = row
hc = 1.973269804e-7                                                     # eV m
slow = -3 * out["second power electron"][0][0]                          # group speed: three times the phase speed's
kd = np.sqrt(2.5e-20 / slow)
print(f"the Crab's electrons of 2.3 PeV, one part in 4e19 slower than long light at most: a wave number of {kd:.2e} per spacing, "
      f"so a spacing of {kd * hc / 2.3e15:.2e} m at most")
out["spacing"] = kd * hc / 2.3e15
(HERE / "sy_even.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
