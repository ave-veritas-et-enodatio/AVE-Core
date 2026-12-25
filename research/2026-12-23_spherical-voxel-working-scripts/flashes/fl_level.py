"""Q2035, Q2037, Q2038. How far up in dB a state of rest stays hidden, for voxels that last and hold on to
their own past as firmly as to their neighbors, with eight or with 24 ties; and the same for flashes.

A thing with energy E and weight m has the level 20 log10(2 E / m c^2). The voxels' state of rest shows
where they change its top speed by as much as its own weight does, (m c^2 / E)^2 / 2.
Added after the lines were fixed, and marked so: light that would fall into pairs, and cosmic rays that
would shake off light on their way (rough: how quarks share a proton's push is put in by a simple form).
"""
import numpy as np
from scipy.special import beta

LD = np.longdouble
HC = 1.973269804e-7                                                     # eV m
ME, MN = 0.51099895e6, 0.93827209e9                                     # eV
PLANCK = 1.616255e-35
CRAB, LIGHT, RAY = 2.3e15, 3.7e15, 3.2e20                               # eV
dB = lambda E, m=ME: 20 * np.log10(2 * E / m)
WAYS = {"edge": (1, 0, 0), "face": (1, 1, 0), "body": (1, 1, 1)}


def pace(kind, what, u, k):
    """E for a wave k along u, k counted for one layer."""
    k = LD(k) * np.array(u, LD) / np.sqrt(LD(sum(y * y for y in u)))
    c, s2 = np.cos(k), np.sin(k) ** 2
    level = lambda x: 2 * np.arcsinh(np.sqrt(x / 2))                    # E from cosh E - 1
    if kind == 8:
        w = (2 * np.sin(k / 2) ** 2).sum()
        if what != "electron":                                          # a phase, and light's two waves
            return level(w)
        return level((w * w + s2.sum()) / (2 * (1 + w)))
    S1, S2 = c.sum(), c[0] * c[1] + c[0] * c[2] + c[1] * c[2]
    if what == "phase":
        return level((6 - S2) / S1 - 1)
    b = -2 * (6 - S2) * S1 + 2 * (s2 * (S1 - c)).sum()
    d = (6 - S2) ** 2 + S1**2 + (s2 * (S1 - c) ** 2).sum()
    return level(2 * d / (-b + np.sqrt(b * b - 4 * s2.sum() * d)) - 1)


power = {8: 2, 24: 4}
layer = {8: 1.0, 24: 1 / np.sqrt(2)}                                    # one layer over the distance of two tied voxels
coef = {}
for kind in (8, 24):
    for what in ("phase", "electron"):
        for way, u in WAYS.items():
            near, far = ((pace(kind, what, u, x) / LD(x) - 1) / LD(x) ** power[kind] for x in (0.02, 0.04))
            coef[kind, what, way] = round(float((4 * near - far) / 3), 7)       # nought along an edge of the net with 24 ties
for way in WAYS:                                                        # light: 8 ties as a phase; 24 ties from fl_equal.py
    coef[8, "light", way] = coef[8, "phase", way]
    coef[24, "light", way] = {"edge": 0.0, "face": 1 / 640, "body": 1 / 540}[way]
print("Pace: E/k - 1 = c k^n, k counted for one layer")
for kind in (8, 24):
    for what in ("phase", "light", "electron"):
        print(f"   {kind:2d} ties, n = {power[kind]}, {what:8s}:", "  ".join(f"{way} {coef[kind, what, way]:+.6f}" for way in WAYS))
    same = [coef[kind, "electron", w] / coef[kind, "light", w] for w in WAYS if abs(coef[kind, "light", w]) > 1e-9]
    print(f"      electron over light: {np.round(same, 6)}; 2^n = {2 ** power[kind]}")

worst = {k: max(abs(coef[k, "electron", w]) for w in WAYS) * (power[k] + 1) for k in (8, 24)}
sizes = {"3.5e-29 m": 3.5e-29, "1e-31 m": 1e-31, "a Planck length": PLANCK}


def shows(kind, size, m=ME, share=1.0):
    """Energy at which the voxels change the top speed as much as the thing's own weight does."""
    n, a = power[kind], size * layer[kind]
    return (m * m * (HC / a) ** n / (2 * worst[kind] * share)) ** (1 / (n + 2))


def finest(kind, E, m=ME, share=1.0):
    n = power[kind]
    return HC / E * (m * m / (2 * worst[kind] * share * E * E)) ** (1 / n) / layer[kind]


print(f"\nSeen so far: electrons of 2.3 PeV {dB(CRAB):.1f} dB, light of 3.7 PeV {dB(LIGHT):.1f} dB on an electron's scale")
print("The state of rest shows for an electron at")
for name, size in sizes.items():
    print(f"   {name:16s} eight ties {dB(shows(8, size)):.1f} dB ({shows(8, size):.2e} eV)   24 ties {dB(shows(24, size)):.1f} dB ({shows(24, size):.2e} eV)")
for kind in (8, 24):
    print(f"   {kind} ties: {dB(shows(kind, 1e-32)) - dB(shows(kind, 1e-31)):.2f} dB for each factor of ten; hidden from the Crab's electrons below {finest(kind, CRAB):.2e} m")
print(f"   ratio {finest(24, CRAB) / finest(8, CRAB):.2e}")

print("\nFlashes: levels between two things that meet, 40 log10 of their shared energy over an electron's weight")
two = lambda rs: 40 * np.log10(rs / ME)
for name, size in sizes.items():
    print(f"   {name:16s} three beats {two(3 * HC / size):.0f} dB, 3.5 beats {two(3.5 * HC / size):.0f} dB")
print(f"   the hardest cosmic ray on air {two(np.sqrt(2 * RAY * MN)):.0f} dB, the largest collider (13.6 TeV) {two(13.6e12):.0f} dB")

print("\nADDED AFTER. Light of 3.7 PeV must not fall into a pair")
y = np.linspace(1e-4, 0.25, 200001)                                     # product of the two shares
for kind in (8, 24):
    n = power[kind]
    left = 1 - 3 * y if n == 2 else 1 - 5 * y + 5 * y * y               # the two shares to the power n + 1, added up
    best = max((coef[kind, "light", w] - coef[kind, "electron", w] * left).max() for w in WAYS)
    if best < 1e-6:
        print(f"   {kind} ties: no pair lies lower than light (best {best:.1e}), so no bound at this order")
        continue
    lim = {w: ((ME**2 / (2 * y)) / np.where((x := coef[kind, "light", w] - coef[kind, "electron", w] * left) > 1e-12, x, np.nan)) for w in WAYS}
    print(f"   {kind} ties: tied voxels at most", {w: f"{HC / LIGHT * (np.nanmin(v) / LIGHT**2) ** (1 / n) / layer[kind]:.1e} m" for w, v in lim.items()})

print("\nADDED AFTER, ROUGH. A cosmic ray of 3.2e20 eV must not shake off light on its way")
up = lambda j: 2 * beta(0.7 + j, 4.3) / beta(0.7, 4.3)                  # how two up quarks share a proton's push, to the power j
down = lambda j: beta(0.7 + j, 5.5) / beta(0.7, 5.5)                    # and one down quark
share = {n: up(n + 1) + down(n + 1) for n in (2, 4)}
print(f"   quarks' shares of a proton's push: added up {up(1) + down(1):.2f}, to the third power {share[2]:.4f}, to the fifth {share[4]:.4f} (simple form for three quarks)")
yy = np.linspace(1e-4, 0.9999, 100001)
for kind in (8, 24):
    n = power[kind]
    for A, name in ((1, "a proton"), (4, "helium"), (56, "iron")):
        out = {}
        for w in WAYS:
            cx = coef[kind, "electron", w] * share[n] / A**n
            gain = cx * (1 - (1 - yy) ** (n + 1)) - coef[kind, "light", w] * yy ** (n + 1)
            need = (A * MN) ** 2 / (2 * RAY**2) * yy / (1 - yy)
            ok = gain > 1e-15
            out[w] = HC / RAY * (np.min(need[ok] / gain[ok])) ** (1 / n) / layer[kind] if ok.any() else np.inf
        print(f"   {kind:2d} ties, {name:8s}: tied voxels at most", {w: f"{v:.1e} m" if np.isfinite(v) else "no bound" for w, v in out.items()}, f"= {min(out.values()) / PLANCK:.2g} Planck lengths along the worst way")
