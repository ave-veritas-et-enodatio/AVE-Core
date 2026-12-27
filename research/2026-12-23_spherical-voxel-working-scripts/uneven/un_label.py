"""Line Q2606. Ports that tell a neutrino from an electron: the step through port j times 1 + eps tau.n_j. The filled levels resist an even W field,
which turns the label by theta D_jc / 2 about tau_a at contact j. E'' over theta^2, a mean over the nine ways (a, c), gives the W's weight. Worked at
theta = 0 by the second-order formula for the sum of the levels of a net of two sorts. With eps = 0 the sum is nought on a net without end, so its
integrand is taken off point by point.
Nets: 'ports', the four-port net, arrows n_j spread like the contacts; it has whole lines of further light waves at its zone's edge (section 9ZA).
'cubic', added after the lines: the textbook electron at m = 0, one light point, arrows n_x, n_y, n_z along three axes of the label's space.
python3 un_label.py NET RUNS EPS ...; writes out/label_NET_EPS.json."""
import sys
import numpy as np
from un_net import D, S, S0, SD, VOXEL, save

HOP = 5.638e12                                                                        # GeV, hbar c over 3.5e-29 m
dag = lambda x: x.conj().transpose(0, 2, 1)


def ports(k, eps):
    """T, the block of the net's matrix from the one sort to the other; its nine first derivatives in theta; its second, added up over the nine ways."""
    w = np.exp(1j * k @ D.T)
    step = np.stack([np.kron(1j * SD[j], S0 + eps * SD[j]) for j in range(4)])
    first = [np.einsum('kj,jab->kab', w, step @ np.kron(S0, 1j * S[a] / 2) * D[:, c, None, None]) for a in range(3) for c in range(3)]
    return np.einsum('kj,jab->kab', w, step), first, np.einsum('kj,jab->kab', w, -step * 3 / 4)


def cubic(k, eps):
    fore = [np.kron((S0 - S[c]) / 2, S0 + eps * S[c]) for c in range(3)]               # with exp(i k_c), and the label turned after
    back = [np.kron((S0 + S[c]) / 2, S0 + eps * S[c]) for c in range(3)]
    w = np.exp(1j * k)[:, :, None, None]
    T = 3 * np.eye(4) - sum(w[:, c] * fore[c] + w[:, c].conj() * back[c] for c in range(3))
    G = [np.kron(S0, 1j * S[a] / 2) for a in range(3)]
    first = [-(w[:, c] * (fore[c] @ G[a]) - w[:, c].conj() * (G[a] @ back[c])) for a in range(3) for c in range(3)]
    return T, first, sum(w[:, c] * fore[c] + w[:, c].conj() * back[c] for c in range(3)) * 3 / 4


def second(net, k, eps):
    """E'' per voxel at each wave number, a mean over the nine ways, in steps."""
    T, first, bend = net(k, eps)
    U, s, V = np.linalg.svd(T)
    U, V = dag(U), dag(V)
    out = np.einsum('kab,kbc,kca->k', U, bend, V).real
    inv = 1 / (2 * (s[:, :, None] + s[:, None, :]))
    for one in first:
        X = U @ one @ V
        out = out + (abs(X - dag(X)) ** 2 * inv).sum((1, 2))
    return -out / 9 / (2 if net is ports else 1)                                      # two voxels a cell, or one


def lowest(net, k, eps):
    return np.linalg.svd(net(k, eps)[0], compute_uv=False)[:, -1]


def whole(net, eps, rng, fine=3., near=1.5, start=16, piece=40000):
    """The mean of E'' over the zone. Small boxes, each cut in eight as long as a light wave runs through it or close by and its side is over eps / fine;
    in every box that is left the sum is read at two random places. Four ports: 0 <= z <= y <= x of a cube that holds the zone twice, and its mirror
    image; the mean over the nine ways is alike at all wave numbers that the 24 turns of a cube link. Cubic: the whole zone."""
    if net is cubic:
        scale, side = np.pi, 2 / start
        c = (np.stack(np.meshgrid(*[np.arange(start)] * 3, indexing='ij'), -1).reshape(-1, 3) + .5) * side - 1
        n = np.ones(len(c))
        room = 8.
    else:
        scale, side = 2 * np.pi / (4 / np.sqrt(3)), 1 / start
        c = np.array([(i, j, l) for i in range(start) for j in range(i + 1) for l in range(j + 1)])
        n = np.array([1 if i == j == l else 3 if i == j or j == l else 6 for i, j, l in c], float)
        c = (c + .5) * side
        c, n = np.vstack([c, -c]), np.concatenate([n, n])
        room = 2.
    E = raw = boxes = 0
    corner = np.stack(np.meshgrid(*[(-.25, .25)] * 3, indexing='ij'), -1).reshape(-1, 3)
    while len(c):
        cut = np.zeros(len(c), bool)
        if side * scale > eps / fine:
            for i in range(0, len(c), piece):
                k = c[i:i + piece] * scale
                cut[i:i + piece] = np.minimum(lowest(net, k, eps), lowest(net, k, 0.)) < near * side * scale
        keep, m = c[~cut], n[~cut]
        for i in range(0, len(keep), piece):
            for _ in range(2):
                k = (keep[i:i + piece] + side * (rng.random((len(keep[i:i + piece]), 3)) - .5)) * scale
                e, e0 = second(net, k, eps), second(net, k, 0.)
                E, raw = E + (m[i:i + piece] * (e - e0)).sum() * side ** 3 / 2, raw + (m[i:i + piece] * e0).sum() * side ** 3 / 2
        boxes += len(keep)
        c, n = (c[cut][:, None] + corner[None] * side).reshape(-1, 3), np.repeat(n[cut], 8)
        side /= 2
    return E / room, raw / room, boxes


if __name__ == '__main__':
    net = {'ports': ports, 'cubic': cubic}[sys.argv[1]]
    runs = int(sys.argv[2])
    for eps in map(float, sys.argv[3:]):
        out = np.array([whole(net, eps, np.random.default_rng(seed)) for seed in range(runs)])
        E, sd = out[:, 0].mean(), out[:, 0].std(ddof=1) / np.sqrt(runs)
        save('label_%s_%g' % (sys.argv[1], eps), {'eps': eps, 'runs': runs, 'E': E, 'its scatter': sd, 'E over eps': E / eps, 'E over eps^2': E / eps ** 2,
                                                  'the same sum at eps = 0, nought without end': out[:, 1].mean(), 'boxes': out[0, 2]})
