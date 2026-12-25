"""Q1422, and the same rule's figures for voxels in good order: four ports (the net of diamond) and, beside it, six (simple cubic).

Rule 2 on a net that repeats: H(k) of the few voxels in one repeat. b from E^2 = k^2 [1 - b (ks)^2] by direction, the most and the least over
all directions; the weight's pull is r exactly (a slope leaves nothing over there). Writes out/order.json."""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cl_net import SIG                                                                                        # noqa: E402

D4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)


def four(k, r, m=0.0):
    """levels squared over 1/s^2 for k in units of 1/s; gap d = s root(3)/2, area over room = 3/(2 d)"""
    d = np.sqrt(3) / 2
    f = np.exp(1j * d * (D4 @ k))
    a = 1.5 / d
    hop = -0.5j * a * np.einsum("a,ai,ist->st", f, D4, SIG)
    P = np.block([[np.zeros((2, 2)), hop], [hop.conj().T, np.zeros((2, 2))]])
    w = 0.5 * r * a / d
    W = np.kron(np.array([[4 * w + m, -w * f.sum()], [-w * f.sum().conj(), 4 * w + m]]), np.eye(2))
    return np.sort(np.linalg.eigvalsh(np.block([[P, W], [W, -P]])))


def six(k, r, m=0.0):
    p, w = np.sin(k), r * (1 - np.cos(k)).sum() + m
    e = np.sqrt((p ** 2).sum() + w ** 2)
    return np.array([-e, -e, e, e])


def b_of(net, kh, r):
    out = []
    for ks in (0.05, 0.1):
        w = net(kh * ks, r)
        e = w[w > 0][:2]
        out.append((1 - (e ** 2).mean() / ks ** 2) / ks ** 2)
    return (4 * out[0] - out[1]) / 3


rng = np.random.default_rng(2)
K = rng.standard_normal((400, 3))
K = np.vstack([K / np.linalg.norm(K, axis=1)[:, None], np.eye(3), D4, np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]]) / np.sqrt(2)])
out = {}
for name, net in (("four", four), ("six", six)):
    rows = []
    for r in (0.25, 0.5, 0.75, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0, 3.0):
        b = np.array([b_of(net, kh, r) for kh in K])
        rows.append(dict(r=r, least=float(b.min()), most=float(b.max()), least_dir=K[b.argmin()].round(3).tolist(), most_dir=K[b.argmax()].round(3).tolist()))
        x = rows[-1]
        print(f"{name} ports r {r:4.2f}: b from {x['least']:+.4f} along {x['least_dir']} to {x['most']:+.4f} along {x['most_dir']}")
    ks, ms = 0.02, 0.01
    w = net(np.array([ks, 0, 0]), 1.0, ms)
    pull = ((w[w > 0][:2] ** 2).mean() - ms ** 2 - ks ** 2) / (ks ** 2 * ms)
    print("   weight's pull at r = 1:", round(pull, 4))
    out[name] = dict(rows=rows, pull_at_1=float(pull))
json.dump(out, open(os.path.join(HERE, "out", "order.json"), "w"), indent=1)
