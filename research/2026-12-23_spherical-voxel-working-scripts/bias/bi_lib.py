"""What the bias scripts share: figures, nets and grids. Lengths in contact lengths a, energies in hbar c/a unless a line says hops. The bias is the branch's coat, 246.2 GeV as one wave."""
import json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
sys.path.insert(0, os.path.join(HERE, "..", "stuff"))
HC = 1.973269804e-16                                                                            # GeV m
V, MW, MZ, MH, MT, ME = 246.21964, 80.3692, 91.188, 125.13, 172.57, 510.99895e-6                 # GeV
SPACINGS = {"5e-28 m": 5e-28, "3.5e-29 m": 3.5e-29}
ROOM = {"six ports": 1., "four ports": 8 / (3 * math.sqrt(3)), "three ports": 2 * math.sqrt(2)}      # room per voxel, a^3


def phases(n, shift=.5):
    q = (np.arange(n) + shift) / n * 2 * np.pi
    return [x.ravel() for x in np.meshgrid(q, q, q, indexing="ij")]


def plain(net, n):
    """Squared rates of a plain wave on every voxel of the net, one row per phase triple. Same pull at each contact; long waves run at light's speed. For all three nets the mean square is 6 (c/a)^2."""
    a, b, c = phases(n)
    if net == "six ports":
        return (6 - 2 * np.cos(a) - 2 * np.cos(b) - 2 * np.cos(c))[:, None]
    if net == "four ports":
        g = np.abs(1 + np.exp(1j * a) + np.exp(1j * b) + np.exp(1j * c))
        return 1.5 * np.stack([4 - g, 4 + g], 1)
    M = np.zeros((len(a), 4, 4), complex)                                                        # three ports: four kinds of place, each joined once to each other
    M[:, 0, 1:] = 1; M[:, 1, 2] = np.exp(1j * a); M[:, 2, 3] = np.exp(1j * b); M[:, 3, 1] = np.exp(1j * c)
    M = M + np.conj(np.swapaxes(M, 1, 2))
    return np.clip(2 * (3 - np.linalg.eigvalsh(M)), 0, None)


def endless(f, ns, power=2):
    """Value for an endless net from two grids whose error falls as 1/n^power; also the grids themselves."""
    v = [f(n) for n in ns]; r = (ns[-1] / ns[-2]) ** power
    return v[-1] + (v[-1] - v[-2]) / (r - 1), dict(zip(ns, v))


def save(name, out):
    json.dump(out, open(os.path.join(OUT, name + ".json"), "w"), indent=1); print(json.dumps(out, indent=1))
