"""Q2720 to Q2723 and Q2733: one corner at a time. Writes out/corner.json.

passes        a corner without a stop: lanes that come in (half, seam) -> lanes that go out. The forward half comes in along -n with its half unit along -n and goes out
              along n; the backward half has its half unit the other way round. Own half (2/W) root(w_a w_b) <n_b|-n_a>, other half e^(i theta) [1 - (2/W) root(w_a w_b) <-n_b|-n_a>].
one set       how many sets of strengths balance at all corners of a foam at once
two halves    a corner as even as a tetrahedron: what the even wave leaves over, turned with the corner
trade         the three passes of section 9CY by way of one corner, every three of its seams, both ways round: half the trace of the turn, -1 for a clean minus"""
import itertools
import json
import os

import ho_net as ho
import numpy as np

EVEN = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)


def up(n):
    """the half unit along n, and along -n as time run backward makes it: |-n> = i sigma_y (|n>)*"""
    n = np.asarray(n, float)
    v = np.stack([1 + n[..., 2], n[..., 0] + 1j * n[..., 1]], -1)
    low = np.abs(v[..., 0]) < 1e-9
    v[low] = [0, 1]
    v = v / np.linalg.norm(v, axis=-1, keepdims=True)
    return v, np.stack([v[..., 1].conj(), -v[..., 0].conj()], -1)


def corner(n, w, theta=-np.pi / 2):
    """8 x 8: lanes in (forward half by seams 1 to 4, backward half) -> lanes out, for strengths w and directions n out of the corner"""
    f, g = up(n)                                                          # |n>, |-n>
    root = 2 * np.sqrt(np.outer(w, w)) / w.sum()
    own_f, own_g = root * (f.conj() @ g.T), root * (g.conj() @ f.T)       # forward: comes in as |-n>, goes out as |n>; backward the other way
    turn_f = np.exp(1j * theta) * (np.eye(4) - root * (g.conj() @ g.T))   # forward in as |-n>, backward out as |-n>
    turn_g = np.exp(1j * theta) * (np.eye(4) - root * (f.conj() @ f.T))
    return np.block([[own_f, turn_g], [turn_f, own_g]])


def even_lanes(n, w):
    """the even wave with half unit up and down, forward and backward half: amplitudes in and out, 8 x 4"""
    f, g = up(n)
    r = np.sqrt(w)[:, None]
    z = np.zeros((4, 2))
    return np.block([[r * g.conj(), z], [z, r * f.conj()]]), np.block([[r * f.conj(), z], [z, r * g.conj()]])


def study(net):
    seam, other, sign = ho.ports(net)
    d, w = net["n"][seam] * sign[:, :, None], net["w"][seam]
    pull = np.linalg.norm(d.sum(1), axis=1)
    ang = np.degrees(np.arccos(np.clip(np.einsum("nic,njc->nij", d, d), -1, 1)))[:, *np.triu_indices(4, 1)]
    out = dict(corners=net["N"], pull=float(np.sqrt((pull ** 2).mean())), angles=[float(ang.mean()), float(ang.std())])
    lossless = passed = sym = back = 0.0
    echo, plain = [], []
    eta = np.diag([1] * 4 + [-1] * 4)
    for n, x in zip(d, w):
        S = corner(n, x)
        a, b = even_lanes(n, x)
        lossless = max(lossless, abs(S.conj().T @ S - np.eye(8)).max())
        passed = max(passed, abs(S @ a - b).max() / np.sqrt(x.sum()))
        sym = max(sym, abs(S.T + eta @ S @ eta).max())
        back = max(back, abs(np.diag(S)).max())
        echo.append(abs(np.diag(S[4:, :4])) ** 2)
        plain.append(np.diag(2 * np.sqrt(np.outer(x, x)) / x.sum() - np.eye(4)) ** 2)
    echo, plain = np.array(echo), np.array(plain)
    out.update(lossless=float(lossless), even_wave_passes=float(passed), time_backward=float(sym), own_half_back=float(back), other_half_back=float(echo.mean()), other_half_most=float(echo.max()),
               as_a_plain_wave=float(abs(echo - plain).max()), alike_lossless=float(max(abs((lambda S: S.conj().T @ S - np.eye(8))(corner(n, np.ones(4)))).max() for n in d)))
    # one set of strengths: sum of w n at every corner
    A = np.zeros((3 * net["N"], net["M"]))
    for i in range(4):
        for c in range(3):
            A[3 * np.arange(net["N"]) + c, seam[:, i]] += d[:, i, c]
    s, v = np.linalg.svd(A, full_matrices=False)[1:]
    y = v[-1] * np.sign(v[-1].sum())
    out.update(sets=int((s < 1e-9 * s[0]).sum()), next_worst=float(s[-2] / s[0]), smallest=float(y.min() / y.max()), is_the_area=float(abs(y / np.linalg.norm(y) - net["w"] / np.linalg.norm(net["w"])).max() / (net["w"] / np.linalg.norm(net["w"])).max()))
    # a trade by way of each corner
    c = trade(d)
    out["trade"] = dict(mean=float(c.mean()), worst=float(c.max()), under_minus_half=float((c < -0.5).mean()), corners_all_under=float((c < -0.5).all(1).mean()), a_plus=float((c > 0).mean()))
    return out, pull, c


def click(n):
    """a third of a turn of half a unit about n"""
    return np.cos(np.pi / 3) * np.eye(2) - 1j * np.sin(np.pi / 3) * np.einsum("...c,cst->...st", n, ho.SIG)


def trade(d):
    """corners x (four times three seams, both ways round): pass x -> y is the click of x, then that of y backward"""
    R = click(d)
    D = np.conj(np.swapaxes(R, -1, -2))
    go = lambda x, y: D[:, y] @ R[:, x]
    out = []
    for three in itertools.combinations(range(4), 3):
        for a, b, c in (three, three[::-1]):
            out.append(np.trace(go(c, b) @ go(b, a) @ go(a, c), axis1=1, axis2=2).real / 2)
    return np.array(out).T


def own_turns():
    """section 9MB: four turns at right angles, 1, i, j, k; the same three passes"""
    q = np.array([np.eye(2), *(-1j * ho.SIG)])
    D = np.conj(np.swapaxes(q, -1, -2))
    go = lambda x, y: D[y] @ q[x]
    return [float(np.trace(go(c, b) @ go(b, a) @ go(a, c)).real / 2) for t in itertools.combinations(range(4), 3) for a, b, c in (t, t[::-1])]


def halves():
    """at the even corner: the leftover of the lanes in and out for one half, and what a third of a turn about seam 1 does to the one way there is to join them"""
    w = np.ones(4)
    f, g = up(EVEN)
    own = corner(EVEN, w)[:4, :4]                                         # rank two, antisymmetric in lanes named after time run backward
    eps = np.zeros((4,) * 4)
    for p in itertools.permutations(range(4)):
        eps[p] = np.linalg.det(np.eye(4)[list(p)])
    rest = 0.5 * np.einsum("abcd,cd->ab", eps, own.conj())               # the only antisymmetric one on what is left over, up to a phase
    whole = own + rest
    checks = dict(antisymmetric=float(abs(own + own.T).max()), whole_is_lossless=float(abs(whole.conj().T @ whole - np.eye(4)).max()), passes=float(abs(whole @ g.conj() - f.conj()).max()))
    # turn the corner by a third about seam 1: lanes 2 3 4 change places and each lane takes the phase of its turned half unit
    th = 2 * np.pi / 3
    n = EVEN[0]
    U = np.cos(th / 2) * np.eye(2) - 1j * np.sin(th / 2) * np.einsum("c,cst->st", n, ho.SIG)
    K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    O = np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K
    to = [int(np.argmin(np.linalg.norm(EVEN - O @ v, axis=1))) for v in EVEN]
    Lin, Lout = np.zeros((4, 4), complex), np.zeros((4, 4), complex)
    for a, b in enumerate(to):
        Lin[b, a], Lout[b, a] = g[b].conj() @ U @ g[a], f[b].conj() @ U @ f[a]
    turned = lambda S: Lout @ S @ Lin.conj().T
    ph = lambda S: complex((S.conj() * turned(S)).sum() / (abs(S) ** 2).sum())
    a, b = ph(own), ph(rest)
    checks.update(even_part_turned=[abs(a), float(np.degrees(np.angle(a)))], rest_turned=[abs(b), float(np.degrees(np.angle(b)))])
    p = [own[0, 1] * own[2, 3], own[0, 2] * own[3, 1], own[0, 3] * own[1, 2]]
    checks["three_axes"] = [float(np.degrees(np.angle(z / p[0]))) % 360 for z in p]
    checks["three_axes_sizes"] = [float(abs(z)) for z in p]
    return checks


if __name__ == "__main__":
    S = corner(EVEN, np.ones(4))
    out = dict(even=dict(on_own_half=float((abs(S[1:4, 0]) ** 2).sum()), each=float(abs(S[1, 0]) ** 2), back_other_half=float(abs(S[4, 0]) ** 2), on_other_half_each=float(abs(S[5, 0]) ** 2), trade=float(trade(EVEN[None]).max())),
               two_halves=halves(), own_turns=own_turns())
    print("even corner:", out["even"])
    print("two halves:", out["two_halves"])
    print("own turns at right angles, trades:", out["own_turns"])
    for kind in ("kelvin", "evened", "fell"):
        rows, pulls, trades = [], [], []
        for vox, seeds in ((54, 6), (125, 2)) if kind != "kelvin" else ((54, 1),):
            for s in range(seeds):
                r, p, c = study(ho.foam(kind, vox, s))
                rows.append(r), pulls.append(p), trades.append(c)
        p, c = np.concatenate(pulls), np.concatenate(trades)
        worst = lambda k: max(r[k] for r in rows)
        out[kind] = dict(foams=len(rows), corners=len(p), pull=float(np.sqrt((p ** 2).mean())), pull_most=float(p.max()), angles=[float(np.mean([r["angles"][i] for r in rows])) for i in (0, 1)], sets=sorted({r["sets"] for r in rows}),
                         **{k: worst(k) for k in ("lossless", "even_wave_passes", "time_backward", "own_half_back", "other_half_most", "as_a_plain_wave", "is_the_area")}, alike_not_lossless=min(r["alike_lossless"] for r in rows),
                         next_worst=min(r["next_worst"] for r in rows), other_half_back=float(np.average([r["other_half_back"] for r in rows], weights=[r["corners"] for r in rows])),
                         trade=dict(mean=float(c.mean()), worst=float(c.max()), trades_under=float((c < -.5).mean()), corners_under=float((c < -.5).all(1).mean()), corners_mean_under=float((c.mean(1) < -.5).mean()), plus=float((c > 0).mean())))
        print(kind, json.dumps(out[kind]))
    json.dump(out, open(os.path.join(ho.OUT, "corner.json"), "w"), indent=1)
