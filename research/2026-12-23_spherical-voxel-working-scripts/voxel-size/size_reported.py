"""Figures reported beside the test lines of the voxel-size note (R1), and checks added after the lines were worked.

Usage: python3 size_reported.py <out.json>
Reads the nets of size_nets.py and the helpers of size_tests.py. Nothing is stepped in time."""
import itertools
import json
import sys

import numpy as np
from scipy.optimize import minimize

from size_nets import Net, directions, quartic
from size_tests import (BETA_MIN, C0, E2_NEW, E2_OLD, E_TOP, HBAR_C, ME, Hopper, coefficients, diamond_v, nets,
                        rolloff, two_waves)

PLANCK_LENGTH, PLANCK_ENERGY = 1.616255e-35, 1.220890e28      # m, eV
ELECTRON_LENGTH = HBAR_C / ME
SHOWER, SHOWER_ENERGY = 1.7e22, 9.57e14        # eV: light that makes ordinary air showers (Satunin 2021); the event's energy
CRAB_SECOND = 2e25                             # eV, scale of a second-order term of either sign for the electron (Liberati 2012)
CRAB_FIRST = 1e-5                              # first-order term of the electron in Planck units (Maccione 2007)
LEP = 104.5e9                                  # eV, beam energy, from memory
TWIST = 1e-16                                  # first-order split of light's two hands in Planck units (Goetz 2014)
HINT = {"central": 1.30e-7, "low": 0.95e-7, "high": 1.86e-7}   # Planck energies: the 300 TeV event read as slowed light (2025)
BETA_MAX = {"srs": 3 / 16 - 1 / 72, "diamond": 2 / 27, "simple cubic": 1 / 24}
FIRST = 1 / (2 * np.sqrt(3))                   # the first-order coefficient on diamond (line V6)
DIRS = directions()
out = {}


def report(name, **items):
    out[name] = json.loads(json.dumps(items, default=float))
    print(name)
    for key, value in out[name].items():
        print("   ", key, "=", value)


def ceilings():
    """Every ceiling that follows from the published figures, and the electron's length counted in voxels at each."""
    rows = {}
    for net in nets:
        root = np.sqrt(2 * BETA_MIN[net.name])
        rows[net.name] = {"arrival, old limit": HBAR_C / E2_OLD / root, "arrival, new limit": HBAR_C / E2_NEW / root,
                          "ordinary showers": HBAR_C / SHOWER / root}
    rows["simple cubic"]["Crab electrons, diagonal"] = HBAR_C / CRAB_SECOND * np.sqrt(3 / (1 / 3))
    rows["simple cubic"]["Crab electrons, edge"] = HBAR_C / CRAB_SECOND * np.sqrt(3)
    rows["diamond"]["Crab electrons, first order"] = CRAB_FIRST * PLANCK_LENGTH / (2 * FIRST)
    rows["diamond"]["LEP electrons do not radiate"] = ME ** 2 * HBAR_C / (4 * FIRST * LEP ** 3)
    rows["diamond"]["light does not part, in Planck lengths"] = 18 * ME ** 2 * HBAR_C / E_TOP ** 3 / PLANCK_LENGTH
    counts = {f"{name}, {key}": ELECTRON_LENGTH / d for name, table in rows.items() for key, d in table.items() if "Planck" not in key}
    report("ceilings in m", **rows)
    report("electron's length over the ceiling", **counts)
    d = 5e-28
    report("spheres inside one electron's length at 5e-28 m", srs=4 / 3 * np.pi * (ELECTRON_LENGTH / d) ** 3 * nets[0].n / nets[0].volume)


def parting(electron, light):
    """Largest voxel through which light of the record energy does not part, both waves rolling off at second order (line V6c)."""
    return np.sqrt(6 * electron) / (electron - light) * ME * HBAR_C / E_TOP ** 2


def further_hop():
    """Diamond with a hop of three contacts beside the hop of one: levels -s (1 + g s^2), s = sqrt(4 -+ V)."""
    rows, mended = {}, []
    for g in (0.0, 1 / 12, 1 / 12 * 1.001):
        found = []
        for n in DIRS:
            def level(q, branch):
                s = np.sqrt(4 + branch * diamond_v(q * n))
                return -s * (1 + g * s * s)
            rest = level(0.0, 1)
            electron = coefficients(lambda q: level(q, -1) - rest)
            positron = coefficients(lambda q: rest - level(q, +1))
            found.append(electron[:2] + positron[:2] + (quartic(n),))
            if g == 1 / 12:
                mended.append(parting(-electron[1], (3 - quartic(n)) / 36))
        found = np.array(found)
        rows[f"g = {g:.6f}"] = {"electron first order": [found[:, 0].min(), found[:, 0].max()],
                                "positron first order": [found[:, 2].min(), found[:, 2].max()],
                                "electron second order": [found[:, 1].min(), found[:, 1].max()],
                                "positron second order": [found[:, 3].min(), found[:, 3].max()]}
    # the same on the matrix itself: H + g H^3 has just these levels, so the closed form is checked there
    hop = Hopper(nets[1])
    k = np.array([0.3, -0.2, 0.5])
    h = hop.matrix(k)
    direct = np.linalg.eigvalsh(h + h @ h @ h / 12)
    plain = hop.levels(k)
    rows["ceiling once the hop is exact, m"] = [min(mended), max(mended)]
    rows["matrix against closed form"] = float(np.abs(direct - np.sort(plain * (1 + plain ** 2 / 12))).max())
    for g in (-0.1, 0.1):                                       # levels -s + g s^2: the hop of two adds nothing in V squared
        def two(q, branch):
            s2 = 4 + branch * diamond_v(q * DIRS[13])
            return -np.sqrt(s2) + g * s2
        rest = two(0.0, 1)
        rows[f"hop of two contacts, {g}"] = {"electron": coefficients(lambda q: two(q, -1) - rest)[0],
                                             "positron": coefficients(lambda q: rest - two(q, 1))[0]}
    report("a hop of three contacts on diamond", **rows)
    left = abs(rows["g = 0.083417"]["electron first order"][0]) / 1e-3     # first-order term left per unit of error in the hop
    whole = 18 * ME ** 2 * HBAR_C / E_TOP ** 3                              # the ceiling with no such hop
    report("how exact that hop must be", at_5e_28=FIRST * whole / (left * 5e-28), at_3p34e_35=FIRST * whole / (left * 3.34e-35))


def any_electron():
    """The ceiling if the electron's wave rolls off r times as strongly as light's, whatever the electron is.

    Light k parts into a pair if some share y = x(1-x) has 1 + 2 y K [1 - r (1 - 3y)] < 0, with K = beta k^4 d^2 / m^2; if none
    has, the pair is made on a nucleus at a rate cut by the mean of 1/(1 + 2 y K [1 - r (1 - 3y)]). The published shower limit
    fixes how small that mean may be. Leading form only: the slow logarithm in the cross-section is left out."""
    x = np.linspace(0, 1, 400001)[1:-1]
    y = x * (1 - x)
    weight = 1 - 4 * y / 3

    def kept(r, big):
        under = 1 + 2 * y * big * (1 - r * (1 - 3 * y))
        return None if under.min() <= 0 else float((weight / under).mean() / weight.mean())
    at_limit = SHOWER_ENERGY ** 4 / (2 * ME ** 2 * SHOWER ** 2)
    floor = kept(0.0, at_limit)
    rows = {}
    for r in (0, 0.5, 0.9, 0.99, 1, 1.01, 1.03, 1.1, 1.5, 2, 4, 10):
        low, high = 1e-2, 1e12
        for _ in range(80):
            mid = np.sqrt(low * high)
            share = kept(r, mid)
            low, high = (low, mid) if share is None or share < floor else (mid, high)
        factor = np.sqrt(low / at_limit)
        base = HBAR_C / SHOWER / np.sqrt(2)
        rows[str(r)] = {"K": low, "srs, 957 TeV event": base * factor / np.sqrt(BETA_MIN["srs"]),
                        "diamond, 957 TeV event": base * factor / np.sqrt(BETA_MIN["diamond"]),
                        "srs, scaled to 3.3 PeV": base * factor / np.sqrt(BETA_MIN["srs"]) * (SHOWER_ENERGY / E_TOP) ** 2,
                        "diamond, scaled to 3.3 PeV": base * factor / np.sqrt(BETA_MIN["diamond"]) * (SHOWER_ENERGY / E_TOP) ** 2}
    old = at_limit * (HBAR_C / E2_NEW / (HBAR_C / SHOWER)) ** 2
    report("any electron, roll-off r times light's", least_share_of_pairs=floor, share_at_the_arrival_ceiling=kept(0.0, old), **rows)


def ring_push_allowed(split_srs=2.74593, split_diamond=0.877167):
    """The ring-to-ring push that polarized bursts allow. `split` is the greatest split over push strength over (k d)^p, from V3."""
    d = HBAR_C / E2_NEW / np.sqrt(2 * BETA_MIN["srs"])
    k, travel = 3e5 / HBAR_C, 2e26                              # 300 keV and a rough path, order of magnitude only
    d4 = HBAR_C / E2_NEW / np.sqrt(2 * BETA_MIN["diamond"])
    report("ring-to-ring push allowed", srs_at_its_ceiling=2 * TWIST * PLANCK_LENGTH / (split_srs * d),
           srs_ceiling_if_the_push_is_one=2 * TWIST * PLANCK_LENGTH / split_srs,
           diamond_at_its_ceiling_rough=1 / (split_diamond * k ** 3 * travel * d4 ** 2),
           diamond_ceiling_if_the_push_is_one_rough=1 / np.sqrt(split_diamond * k ** 3 * travel))


def uneven_rings(size=0.05, tilt=8, turn=16):
    """The scattering sum of line V7 with the stiffness of each ring uneven in place of the inertia of each contact."""
    x, w = np.polynomial.legendre.leggauss(tilt)
    rows = {}
    for net in nets[:2]:
        def wave(k):
            w2, vec = net.light(k, vectors=True)
            flux = np.abs(net.curl(k) @ vec[:, -2:]) ** 2
            return np.sqrt(w2[-2:]), flux / flux.sum(0)
        found = []
        for n in DIRS[[0, 13]]:
            omega, incoming = wave(size * n)
            speed, total = omega[0] / size, np.zeros(2)
            for ct, wt in zip(x, w):
                for p in 2 * np.pi * (np.arange(turn) + 0.5) / turn:
                    m = np.array([np.sqrt(1 - ct ** 2) * np.cos(p), np.sqrt(1 - ct ** 2) * np.sin(p), ct])
                    k = size * omega[0] / wave(size * m)[0][0]
                    total += wt * 2 * np.pi / turn * k ** 2 / speed * (wave(k * m)[1].T @ incoming).sum(0)
            rate = 2 * np.pi * omega ** 2 / 4 * net.volume / (2 * np.pi) ** 3 * total
            found.extend(rate / speed / (size ** 4 / (2 * np.pi * len(net.rings) / net.volume)))
        rows[net.name] = {"rings per volume": len(net.rings) / net.volume, "sum over sigma^2 k^4/(2 pi n)": [min(found), max(found)]}
    report("uneven rings", **rows)


def flat_push(strength=0.01):
    """Added after V3: on simple cubic a push between flat neighbors only, not those stacked above, does part the waves."""
    net = nets[2]
    along = [int(np.argmax(np.abs(u))) for u in net.unit]

    def split(size):
        worst = 0.0
        for n in DIRS:
            k = size * n
            stiff = [1 + strength * sum(2 * np.cos(k[a]) for a in {along[e] for e, _, _ in ring}) for ring in net.rings]
            w = two_waves(net, k, stiffness=np.diag(stiff))
            worst = max(worst, 2 * (w[1] - w[0]) / (w[1] + w[0]))
        return worst
    a, b = split(0.01), split(0.04)
    report("flat push on simple cubic", power=np.log(b / a) / np.log(4), split_over_strength_over_kd2=b / strength / 0.04 ** 2)


def face_centered():
    """The third net on which the branch has the electron's wave: light's and the electron's roll-off there."""
    a = np.sqrt(2)
    net = Net("face-centered", a / 2 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]]), [[0, 0, 0]], 3)
    betas = []

    # the two waves whose frequency goes to zero with k are the lowest two that are not at rest
    def sound(k):
        w2 = net.light(k)
        w2 = w2[w2 > 1e-7 * (k @ k)]
        return np.sqrt(w2[:2])
    base = sound(1e-2 * DIRS[0])[0] / 1e-2
    for n in DIRS:
        for wave in (0, 1):
            betas.append(rolloff(lambda k: sound(k * n)[wave] / base, 0.05))
    centers, axes = net.ring_geometry()
    up = set()
    for r, ring in enumerate(net.rings):                       # a triangle is a face of a tetrahedron pointing one way or the other
        pts = []
        for e, s, b in ring:
            i, j, shift, _ = net.contacts[e]
            pts.append((net.basis[i] if s > 0 else net.basis[j] + np.array(shift) @ net.cell) + np.array(b) @ net.cell)
        pts = np.array(pts)
        for side in (1, -1):
            top = pts.mean(0) + side * axes[r] * np.sqrt(2 / 3)
            whole = np.round(top @ np.linalg.inv(net.cell), 6)
            if np.abs(whole - np.round(whole)).max() < 1e-4:
                # the fourth corner is a sphere: the tetrahedron's kind is told by which way its corners lie from its middle
                middle = (pts.sum(0) + top) / 4
                corner = np.vstack([pts, top]) - middle
                if np.prod(np.sign(corner), 1).min() > 0:
                    up.add(r)
    report("face-centered light", contacts_per_sphere=2 * net.m, rings=len(net.rings), speed_squared=base ** 2, least_beta=min(betas),
           greatest_beta=max(betas), ceiling_m=HBAR_C / E2_NEW / np.sqrt(2 * min(betas)), faces_of_one_kind=len(up))
    return net, up


def face_centered_electron(net, up):
    hop = Hopper(net, turned=up)
    grid = np.array(list(itertools.product(np.linspace(0, 1, 16, endpoint=False), repeat=3))) @ (net.recip / 2)
    width = np.array([hop.levels(k)[4] - hop.levels(k)[3] for k in grid])
    point = minimize(lambda k: hop.levels(k)[4] - hop.levels(k)[3], grid[width.argmin()], method="Nelder-Mead",
                     options={"xatol": 1e-11, "fatol": 1e-14, "maxiter": 5000}).x
    electron = [coefficients(lambda q: hop.levels(point + q * n)[4]) for n in DIRS]
    positron = [coefficients(lambda q: -hop.levels(point + q * n)[3]) for n in DIRS]
    lights = [rolloff(lambda k: np.sqrt(net.light(k * n)[net.light(k * n) > 1e-7 * k * k][0]) / 0.5, 0.05) for n in DIRS]
    parts = [parting(-e[1], b) for e, b in zip(electron, lights)]
    report("face-centered electron", ceiling_m=[min(parts), max(parts)], meeting_level=[hop.levels(point)[0], hop.levels(point)[7]], meeting_at=point.tolist(),
           speed=[min(e[2] for e in electron), max(e[2] for e in electron)],
           electron_first_order=[min(e[0] for e in electron), max(e[0] for e in electron)],
           positron_first_order=[min(p[0] for p in positron), max(p[0] for p in positron)],
           electron_second_order=[min(e[1] for e in electron), max(e[1] for e in electron)])


def calibrators():
    """What could fix d, with what each route needs. None is a claim that it does."""
    alpha = 1 / 137.035999177
    hint = {}
    for name in ("srs", "diamond"):
        far, near = np.sqrt(2 * BETA_MIN[name]), np.sqrt(2 * BETA_MAX[name])
        hint[name] = {"central": [HBAR_C / (HINT["central"] * PLANCK_ENERGY) / near, HBAR_C / (HINT["central"] * PLANCK_ENERGY) / far],
                      "whole range": [HBAR_C / (HINT["high"] * PLANCK_ENERGY) / near, HBAR_C / (HINT["low"] * PLANCK_ENERGY) / far]}
    report("the 300 TeV event read as our roll-off, m", **hint, scale_GeV=HINT["central"] * PLANCK_ENERGY / 1e9,
           shower_limit_over_it=SHOWER / (HINT["central"] * PLANCK_ENERGY))
    # stiffness of a ring from light's speed and the fine-structure constant on srs, hbar c/d units: 1/(4 pi alpha sqrt 32)
    stiffness = 1 / (4 * np.pi * alpha * np.sqrt(32))
    joule_m = HBAR_C * 1.602176634e-19
    flux = 2.99792458e8 ** 4 / (4 * np.pi * 6.67430e-11)
    size = np.sqrt(stiffness * joule_m / (4 * np.sqrt(2) * flux))
    report("gravity's strength on the fixed-pull reading", ring_stiffness_in_hbar_c_over_d=stiffness, c4_over_4piG_newton=flux,
           size_m_times_root_b_over_n5=size, in_planck_lengths=size / PLANCK_LENGTH)
    screen = {}
    for name, d in (("5.3e-28 m", 5.3e-28), ("2.1e-29 m", 2.1e-29), ("Planck length", PLANCK_LENGTH)):
        screen[name] = 1 / alpha - 2 / (3 * np.pi) * np.log(ELECTRON_LENGTH / d)
    report("one over the fine-structure constant at the grain, electron alone (standard, leading log)", **screen)


if __name__ == "__main__":
    ceilings()
    further_hop()
    any_electron()
    ring_push_allowed()
    flat_push()
    uneven_rings()
    face_centered_electron(*face_centered())
    calibrators()
    json.dump(out, open(sys.argv[1], "w"), indent=1)
