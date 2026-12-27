"""Added after the lines: does the match need flat walls and straight seams? Writes out/bent.json.

Take any point in each voxel, not the middle its walls are cut from. The four points round a corner still span a block with four faces, one for each seam, and the
faces of a block add up to nothing, each area taken along its own normal. So a seam may be bent or lie askew to its triangle, as in a foam at rest: if a step goes by
the triangle's area and the half unit turns along the triangle's normal, the pulls balance at every corner.

moved      points moved by chance, by up to `far` of the voxels' mean spacing. left over: what the pulls miss by, of one seam's pull; even wave: how far the even
           waves are from nought, in beats; one speed: sum over seams of area x normal x (way from corner to corner), less the room times one
off        how far a triangle's normal then lies off its seam, in degrees, half of all seams and 19 of 20 under"""
import json
import os

import ho_net as ho
import numpy as np

FACE = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]                         # as in flowing_net/fn_common.py


def faces(x):
    """area along the normal of a block's four faces, as its corners come, and which way is out: corners x 4 x 3"""
    n, out = [], []
    for f in FACE:
        p, rest = x[:, list(f)], x[:, ({0, 1, 2, 3} - set(f)).pop()]
        n.append(0.5 * np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]))
        out.append(np.sign(((p[:, 0] - rest) * n[-1]).sum(1)))
    return np.stack(n, 1), np.stack(out, 1)


def study(kind, vox, seed, far):
    net = ho.foam(kind, vox, seed)
    raw = net["raw"]
    rng = np.random.default_rng(seed)
    step = rng.standard_normal((raw["n"], 3))
    step *= (far * net["side"] / raw["n"] ** (1 / 3) * rng.random(raw["n"]) ** (1 / 3) / np.linalg.norm(step, axis=1))[:, None]
    x = raw["x"] + step[raw["t"]]                                          # corner, its four voxels, place
    out = faces(raw["x"])[1]                                               # which way is out does not change as points move
    n = faces(x)[0] * out[:, :, None]
    mid = x.mean(1)
    A, way = np.zeros((net["M"], 3)), np.zeros((net["M"], 3))
    for c, f in enumerate(FACE):
        e = raw["f_of_t"][:, c]
        s = np.where(net["a"][e] == np.arange(net["N"]), 1.0, -1.0)
        assert not (net["a"][e] == net["b"][e]).any()
        np.add.at(A, e, 0.5 * s[:, None] * n[:, c])                        # each seam gets the same from both ends
        np.add.at(way, e, s[:, None] * (x[:, list(f)].mean(1) - mid))
    w = np.linalg.norm(A, axis=1)
    new = dict(net, w=w, n=A / w[:, None])
    R = dict(w=w, t=0.5 * w, store=np.ones(net["N"]))
    even = abs(ho.table(new, R) @ np.kron(np.ones((net["N"], 1)), ho.S0)).max()
    P = np.einsum("ei,ej->ij", A, way) / net["V"]
    off = np.degrees(np.arccos(np.clip((A * net["n"]).sum(1) / w, -1, 1)))
    return dict(left_over=float(abs(n.sum(1)).max() / w.mean()), even_wave=float(even), one_speed=float(abs(P - np.eye(3)).max()), off=[float(np.percentile(off, 50)), float(np.percentile(off, 95))])


if __name__ == "__main__":
    out = {}
    for kind in ("kelvin", "evened", "fell"):
        for far in (0.05, 0.10):
            rows = [study(kind, 54, s, far) for s in range(6)]
            out[f"{kind} {far}"] = dict(foams=len(rows), **{k: max(r[k] for r in rows) for k in ("left_over", "even_wave", "one_speed")}, off=np.mean([r["off"] for r in rows], 0).tolist())
            print(kind, far, json.dumps(out[f"{kind} {far}"]), flush=True)
    json.dump(out, open(os.path.join(ho.OUT, "bent.json"), "w"), indent=1)
