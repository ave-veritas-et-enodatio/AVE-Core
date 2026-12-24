"""Works lines Q625 and Q626 and the second part of Q627 of the test note
research/2026-12-24_does-a-melted-skin-keep-a-black-hole-black-..._prereg.md, on nets of voxels at rest
next to a black hole's edge. Solved at fixed rates, layer by layer; nothing is stepped in time.

The net. Layers at rho = 1/2, 3/2, ... spacings from the edge, each voxel with its own clock rate, which is
rho times its own factor. One number u on each voxel. A contact between i and j pulls with
(clock rate there) x stiffness x (u_j - u_i); a voxel's inertia is mass / (its clock rate) x W^2, with W the
wave's measure. Below layer 1 there is nothing: the clock rate is nought there.
Above the disordered layers the net is in order, and every sideways wave is matched to it exactly.

Two ways of keeping what comes back as one wave, both an average over many nets drawn at random:
  window > 0   over rates as well, which keeps what is back within 1/window of the edge's own time units; held against the
               same net in order. This is what the test note fixed.
  window = 0   at one true rate, all delays counted: what a very wide face sends back as one wave. Added.

Usage:
  python ms_net.py check                 the nets' own checks, some 5 s
  python ms_net.py run GROUP K N         share K (0 to N-1) of GROUP: fixed, fast, band, uneven or sizes. With N = 4 a share takes one
                                         to two minutes on one core; set OPENBLAS_NUM_THREADS=1 and run four side by side.
  python ms_net.py sum                   gathers the shares (folder shares/, not kept here) into net.json and prints them
"""
import json
import sys
import time

import numpy as np

from ms_common import HERE, LIMIT, kerr_ring, math, measure, val

RING = measure(kerr_ring(val("GW250114_spin")).real, val("GW250114_spin"))      # the ring-down's measure, 0.632
STILL = measure(0.37367)                                                       # the same without spin, 1.495


# ------------------------------------------------------------------ the net in order, above the disordered layers
def ordered(W, top, e):
    """u at layer top+1 over u at layer top for a sideways wave with sum(2 - 2 cos q) = e > 0: the solution that dies away."""
    e = np.asarray(e, float)
    least = math.sqrt(e.min())
    r = np.zeros(e.shape, complex)
    for n in range(int(top + 40 + (40 + 3 * abs(W)) / least), top, -1):         # (a_n - n r_n) u_n = (n-1) u_(n-1)
        rho = n - 0.5
        r = (n - 1) / (2 * n - 1 + rho * e - W * W / rho - n * r)
    return r


def open_wave(W, top, sign):
    """The wave rho^(sign i W) of the net in order, at layers top and top+1."""
    n0 = int(max(3000, 60 * abs(W)**1.5, 4 * top))

    def smooth(r):
        x, t, ck = W / (2 * r), 0, 1.0
        k = 2 * np.arcsin(x + 0j)
        for j in range(1, 12):
            ck = ck * (2 * j - 1) / (2 * j)
            t += ck / (2 * j + 1) * x**(2 * j) / (2 * j)
        return np.sqrt(1 / np.cos(k / 2)) * np.exp(sign * 1j * W * (np.log(r) - t))
    u1, u0 = smooth(n0 + 0.5), smooth(n0 - 0.5)
    for n in range(n0, top, -1):
        u1, u0 = u0, ((2 * n - 1 - W * W / (n - 0.5)) * u0 - n * u1) / (n - 1)
    return u0, u1


class Above:
    """The net in order above the disordered layers, as the row of equations of the first layer in order. Worked once per job."""

    def __init__(self, W, size, layers):
        N, n = int(np.prod(size)), layers + 1
        rho = n - 0.5
        q = [2 * np.pi * np.fft.fftfreq(s) for s in size]
        e = sum(np.meshgrid(*[2 - 2 * np.cos(p) for p in q], indexing="ij"))
        still = e < 1e-12
        i0, i1 = open_wave(W, n, -1)
        o0, o1 = open_wave(W, n, +1)
        ratio = np.where(still, o1 / o0, ordered(W, n, np.where(still, 1.0, e)))
        where = np.array(np.unravel_index(np.arange(N), size))
        apart = np.ravel_multi_index(tuple((where[a][:, None] - where[a][None, :]) % size[a] for a in range(len(size))), size)
        self.H = np.fft.ifftn(rho * e - n * ratio).ravel()[apart]
        self.H[np.arange(N), np.arange(N)] += n - W * W / rho
        self.i0, self.o0, self.row = i0, o0, (n - W * W / rho) * i0 - n * i1


def straight_back(W, size, layers, make, above=None):
    """The return, averaged over the area.

    size: the sideways shape, (L, L) or (L,). make(n) gives for layer n: which voxels are there, the logarithm of each voxel's
    clock factor, and the stiffness of its contacts toward each side and up.
    """
    above = above or Above(W, size, layers)
    N = int(np.prod(size))
    i = np.arange(N)
    side = [np.roll(i.reshape(size), -1, a).ravel() for a in range(len(size))]
    layer = [make(n) for n in range(1, layers + 1)] + [(np.ones(N, bool), np.zeros(N), None, None)]
    G, below = None, np.zeros(N)                                     # below: weights of the contacts to the layer beneath
    for n in range(1, layers + 1):
        rho = n - 0.5
        there, x, k_side, k_up = layer[n - 1]
        there2, x2 = layer[n][:2]
        up = n * k_up * np.exp((x + x2) / 2) * there * there2
        d = up + below - W * W * np.exp(-x) / rho
        A = np.zeros((N, N), complex) if G is None else -below[:, None] * G * below[None, :]
        for j, k in zip(side, k_side):
            w = rho * k * np.exp((x + x[j]) / 2) * there * there[j]
            d = d + w
            d[j] += w                                                # j is a permutation, so nothing is counted twice
            A[i, j] -= w
            A[j, i] -= w
        d[~there] = 1
        A[i, i] += d
        G = np.linalg.inv(A)
        below = up
    B = G * below[None, :]                                           # u of the last disordered layer = B u of the first in order
    H = above.H - below[:, None] * B
    H[i, i] += below
    s = np.linalg.solve(H, -(above.row + below * above.i0 - below * B.sum(1) * above.i0))
    return s.mean() / above.o0


def in_order(size):
    one = np.ones(int(np.prod(size)))
    return lambda n: (one > 0, 0 * one, [one] * len(size), one)


# ------------------------------------------------------------------ kinds of disorder: kind(rng, size, layers) gives make
def scrambled(name, s):
    def kind(rng, size, layers):
        N = int(np.prod(size))
        one = np.ones(N)
        ln = math.log(s) if name != "cut" and name != "missing" else 0

        def make(n):
            there, x, side, up = one > 0, 0 * one, [one] * len(size), one
            if name == "stiffness":
                side = [np.exp(rng.uniform(-ln, ln, N)) for _ in size]
                up = np.exp(rng.uniform(-ln, ln, N))
            elif name == "cut":
                side = [(rng.random(N) >= s).astype(float) for _ in size]
                up = (rng.random(N) >= s).astype(float)
            elif name == "clocks":
                x = rng.uniform(-ln, ln, N)
            elif name == "slow clocks only":
                x = np.minimum(rng.uniform(-ln, ln, N), 0)
            elif name == "fast clocks only":
                x = np.maximum(rng.uniform(-ln, ln, N), 0)
            elif name == "missing":
                there = rng.random(N) >= s
            else:
                raise ValueError(name)
            return there, x, side, up
        return make
    return kind


def ends_at(width):
    """Columns that end at different depths, from 1.5 to 12 spacings at random, alike over patches of one width."""
    def kind(rng, size, layers):
        grid = [s // width for s in size]
        patches = int(np.prod(grid))
        share = (np.arange(patches) + rng.random(patches)) / patches                     # one draw from each equal slice
        end = np.round(np.exp(math.log(1.5) + math.log(8) * rng.permutation(share))).reshape(grid)
        for a, s in enumerate(size):
            end = np.roll(np.repeat(end, width, axis=a), rng.integers(s), axis=a)
        end, one = end.ravel(), np.ones(int(np.prod(size)))
        return lambda n: (n > end, 0 * one, [one] * len(size), one)
    return kind


def in_step(W, layers):
    """What such columns would send back if all their returns came in step: the mean height of each alone."""
    total = 0
    for end in range(2, 13):
        low, high = max(end - 0.5, 1.5), min(end + 0.5, 12)
        one = np.ones(4)
        total += math.log(high / low) / math.log(8) * abs(straight_back(W, (4,), layers, lambda n: (one * n > end, 0 * one, [one], one)))
    return total


def patches_of_every_size(wide, s):
    """Clock factors at random by up to s either way, alike over patches one doubling of the depth high and `wide` times that broad."""
    def kind(rng, size, layers):
        one, field = np.ones(size[0]), {}
        for j in range(int(math.log2(layers)) + 1):
            w = max(1, int(round(wide * 2**j)))
            x = rng.uniform(-math.log(s), math.log(s), -(-size[0] // w))
            field[j] = np.roll(np.repeat(x, w)[:size[0]], rng.integers(size[0]))
        return lambda n: (one > 0, field[int(math.log2(n))], [one], one)
    return kind


# ------------------------------------------------------------------ the jobs
def jobs(group):
    """(name, measure, size, layers, kind, window, samples, seed)"""
    four = (("stiffness", 10), ("cut", 0.5), ("clocks", 3), ("missing", 0.2))
    L, out = (24, 24), []
    if group == "fixed":                                             # Q625 as the test note fixed it, and how firm it is
        for tag, W in (("with spin", RING), ("no spin", STILL)):
            out += [(f"{k} {s}, {tag}", W, L, 12, scrambled(k, s), 0.1, 16, 625) for k, s in four]
        for tag, size, layers, window, m in (("32 wide", (32, 32), 12, 0.1, 4), ("24 layers", L, 24, 0.1, 8), ("window 0.03", L, 12, 0.03, 16),
                                             ("window 0.2", L, 12, 0.2, 16)):
            out.append((f"clocks 3, with spin, {tag}", RING, size, layers, scrambled("clocks", 3), window, m, 1625))
        out += [(f"{k} 3, with spin", RING, L, 12, scrambled(k, 3), 0.1, 16, 2625) for k in ("slow clocks only", "fast clocks only")]
    if group == "fast":                                              # Q626
        out += [(f"clocks 3, measure {W}", W, L, 40, scrambled("clocks", 3), 0.1, 20, seed)
                for W, seeds in ((0.645, (1,)), (3.0, (1,)), (6.5, (1, 2, 3, 4, 5)), (13.0, (1, 2, 3, 4, 5))) for seed in seeds]
    if group == "band":                                              # added: true rates from half to one and a half times the ring-down's
        out += [(f"{k} {s} at {f} of the ring-down's rate", f * RING, (12, 12), 12, scrambled(k, s), 0, 400, 300 + i)
                for i, f in enumerate((0.5, 0.75, 1, 1.25, 1.5)) for k, s in four + tuple(("clocks", s) for s in (5, 8, 12, 20))]
    if group == "uneven":                                            # Q627, second part
        out += [(f"ends uneven, patches {w} wide", STILL, (400,), 12, ends_at(w), 0.1, m, 627)
                for w, m in ((100, 90), (40, 60), (10, 40), (5, 40), (2, 30))]
        out += [(f"ends uneven both ways, patches {w} wide", STILL, L, 12, ends_at(w), 0.1, m, 1627) for w, m in ((1, 40), (2, 40), (4, 40), (8, 60), (12, 60))]
    if group == "sizes":                                             # reported: unevenness at every size
        for D, m in ((15, 400), (31, 200), (63, 100)):
            out += [(f"patches {w} times as broad as deep, {D} layers", RING, (256,), D, patches_of_every_size(w, 2), 0.1, m, 90) for w in (1, 4)]
            out.append((f"patches without end, {D} layers", RING, (1,), D, patches_of_every_size(1, 2), 0.1, 3000, 90))
    return out


def cost(job):
    N = int(np.prod(job[2]))
    return job[6] * job[3] * (0.3 + 2.4e-7 * N**3 + 1.2e-5 * N**2)


def run(group, k, n):
    load, mine = [0.0] * n, []
    for i, job in sorted(enumerate(jobs(group)), key=lambda q: -cost(q[1])):
        j = load.index(min(load))
        load[j] += cost(job)
        if j == k:
            mine.append(job)
    out, t0 = [], time.time()
    for name, W, size, layers, kind, window, samples, seed in mine:
        W = W + 1j * window
        above = Above(W, size, layers)
        rng = np.random.default_rng(seed)
        R = np.array([straight_back(W, size, layers, kind(rng, size, layers), above) for _ in range(samples)])
        if group == "uneven":
            R = R / in_step(W, layers)
        elif window:
            small = (4,) * len(size)
            R = R / straight_back(W, small, layers, in_order(small))
        out.append(dict(name=name, samples=samples, sum=[R.sum().real, R.sum().imag], squares=float((abs(R)**2).sum()), layers=layers,
                        size=list(size), measure=float(W.real), window=window, worst=float(max(abs(abs(R) - 1))) if not window else None))
    (HERE / "shares").mkdir(exist_ok=True)
    (HERE / "shares" / f"{group}_{k}_of_{n}.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"{group}, share {k} of {n}: {len(mine)} jobs, {time.time() - t0:.0f} s")


def gather():
    out, shares = {}, sorted((HERE / "shares").glob("*.json"))
    if not shares:
        sys.exit("no shares here; run the groups first (net.json is left as it is)")
    for f in shares:
        for q in json.loads(f.read_text()):
            e = out.setdefault(q["name"], dict(q, samples=0, sum=[0, 0], squares=0.0, group=f.name.split("_")[0]))
            e["samples"] += q["samples"]
            e["squares"] += q["squares"]
            e["sum"] = [a + b for a, b in zip(e["sum"], q["sum"])]
    for e in out.values():
        M, m = e["samples"], complex(*e.pop("sum")) / e["samples"]
        spread2 = (e.pop("squares") - M * abs(m)**2) / (M - 1) / M   # the mean's own scatter, squared
        e.update(height=abs(m), scatter=math.sqrt(max(spread2, 0)), power=abs(m)**2 - spread2,        # the scatter's own share taken off
                 power_scatter=math.sqrt(max(2 * abs(m)**2 * spread2 + spread2**2, 0)), phase=float(np.angle(m)))
    return out


def over_the_band(out):
    """Mean power over the five rates of the group band, for each kind."""
    kinds = {}
    for name, e in out.items():
        if e["group"] == "band":
            kinds.setdefault(name.split(" at ")[0], []).append(e)
    return {k: dict(power=sum(e["power"] for e in v) / len(v), power_scatter=math.sqrt(sum(e["power_scatter"]**2 for e in v)) / len(v), rates=len(v))
            for k, v in kinds.items()}


def check():
    """In order: height 1. At true rates nothing is lost, whatever the disorder. All of it on both shapes of net."""
    rng = np.random.default_rng(1)
    for size in ((12, 12), (24,)):
        for W in (RING, 6.45):
            print(f"{str(size):9s} measure {W:<6.3g} in order: off 1 by {abs(abs(straight_back(W, size, 12, in_order(size))) - 1):.1e}", end="")
            for k, s in (("stiffness", 10), ("cut", 0.5), ("clocks", 3), ("missing", 0.2)):
                print(f"; {k} {abs(abs(straight_back(W, size, 12, scrambled(k, s)(rng, size, 12))) - 1):.1e}", end="")
            print()
    # the same drawn skin, matched to the net in order right above it and 28 layers further out: the return must not care
    for size, W in (((10, 10), RING), ((10, 10), 6.45), ((40,), STILL + 0.1j)):
        for k, s in (("cut", 0.5), ("clocks", 3), ("missing", 0.2)):
            drawn = [scrambled(k, s)(rng, size, 12)(n) for n in range(1, 13)]
            near, far = (straight_back(W, size, top, lambda n: drawn[n - 1] if n <= 12 else in_order(size)(n)) for top in (12, 40))
            print(f"{str(size):9s} measure {W:<10.3g} {k:8s} matched at 12 and at 40 layers: differ by {abs(near - far):.1e}")


if __name__ == "__main__":
    if sys.argv[1] == "check":
        check()
    elif sys.argv[1] == "run":
        run(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
    else:
        out = gather()
        band = over_the_band(out)
        (HERE / "net.json").write_text(json.dumps(dict(jobs=out, over_the_band=band), indent=1) + "\n")
        for name, e in band.items():
            print(f"over the band: {name:16s} power {e['power']:.4f} +- {e['power_scatter']:.4f}   {e['power']/LIMIT**2:6.1f} times the limit")
        for name, e in out.items():
            print(f"{e['group']:7s} {name:52s} height {e['height']:.3f} +- {e['scatter']:.3f}   power {e['power']:.4f} +- {e['power_scatter']:.4f}"
                  f"   {e['power']/LIMIT**2:6.1f} times the limit")
