"""Added after: a filling whose units do not exclude each other. On how many strands, labels and hands does it settle?
Usage: gr_plain.py <seed> <media> <starts>
One unit is an end whose half unit of spin something neutral has taken up: a strand (4), a hand and that hand's label (2), sixteen states. Two units on one voxel can share it in six ways: strands and labels both even or both odd,
for two of the left hand and for two of the right (alike, because the medium is alike in a mirror), and strands even or odd for one of each; the odd-odd pairs of the two hands can also change into each other.
That makes five numbers, drawn from one bell curve. The filling is in step everywhere, so its energy on a voxel decides; its size is held fixed."""
import json, sys
import numpy as np
from scipy.optimize import minimize

SHAPE = (4, 2, 2)                                                                                 # strand, hand, label
def forces():
    """Five matrices on the states of two units, even under their exchange, each with largest value one."""
    one = np.eye(256).reshape(SHAPE * 4); half = lambda T, i, s: (T + s * np.swapaxes(T, i, i + 3)) / 2; same = np.eye(2)[None, :, None, None, :, None]; keep = lambda T, S: T * S[..., None, None, None, None, None, None]; even = lambda T: (T + T.transpose(3, 4, 5, 0, 1, 2, 6, 7, 8, 9, 10, 11)) / 2
    like, odd = [half(half(keep(one, same), 0, s), 2, s) for s in (1, -1)]; out = [like, odd] + [even(half(keep(one, 1 - same), 0, s)) for s in (1, -1)] + [odd[:, ::-1][:, :, :, :, ::-1]]; return np.array([T.reshape(256, 256) for T in out])


if __name__ == "__main__":
    seed, media, starts = map(int, sys.argv[1:4]); rng = np.random.default_rng(seed); P = forces(); assert all(abs(p - p.T).max() < 1e-12 for p in P) and [round(np.trace(p)) for p in P[:4]] == [60, 12, 40, 24]; rows = []

    def energy(v, O):
        f = v[:16] + 1j * v[16:]; n = (f.conj() @ f).real; two = np.outer(f, f).ravel(); w = O @ two; e = (two.conj() @ w).real / n ** 2; g = 4 * (w.reshape(16, 16) @ f.conj()) / n ** 2 - 4 * e * f / n; return e, np.concatenate([g.real, g.imag])
    O = np.tensordot(rng.normal(size=5), P, 1); v = rng.normal(size=32); test = max(abs((energy(v + 1e-6 * d, O)[0] - energy(v - 1e-6 * d, O)[0]) / 2e-6 - energy(v, O)[1][i]) for i, d in enumerate(np.eye(32))); assert test < 1e-7, test
    for _ in range(media):
        s = rng.normal(size=5); O = np.tensordot(s, P, 1); found = [minimize(energy, rng.normal(size=32), args=(O,), jac=True, method="L-BFGS-B", options={"ftol": 1e-15, "gtol": 1e-10, "maxiter": 5000}) for _ in range(starts)]; b = min(found, key=lambda r: r.fun)
        f = (b.x[:16] + 1j * b.x[16:]).reshape(SHAPE); f /= np.linalg.norm(f); hands = (abs(f) ** 2).sum((0, 2)); strands = np.linalg.svd(f.reshape(4, 4), compute_uv=False) ** 2; rows.append({"numbers": s.tolist(), "energy": float(b.fun), "on one hand": float(hands.max()), "on each strand": strands.round(6).tolist(), "starts that reach it": int(sum(r.fun < b.fun + 1e-7 for r in found))})
    one, hand = [r["on each strand"][0] > .999 for r in rows], [r["on one hand"] > .999 for r in rows]; out = {"media": media, "on one strand": int(sum(one)), "on one hand": int(sum(hand)), "on one strand, with one label, on one hand": int(sum(a and b for a, b in zip(one, hand))), "least number of starts that reach the lowest": min(r["starts that reach it"] for r in rows), "rows": rows}
    json.dump(out, open("plain_%d.json" % seed, "w")); out.pop("rows"); print(out)
