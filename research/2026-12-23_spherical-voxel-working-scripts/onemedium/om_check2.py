"""A second way for Spec A on a small net (3 grains in a voxel radius): every level worked out at once, the sums over all of them written out, and the strengths changed by a finite amount. Writes check2.json."""
import json
from om_ends import *
R = 3; s = Ends(R); f = s.side(s.at_share(.38)); w = Worked(s, f); a = w.electron()
rest, go = s.parts(f); H = (rest + sum(go) + sum(go).conj().T).toarray(); e, u = np.linalg.eigh(H); n = len(e) // 2; up = u[:, n:n + 2]; E = e[n:n + 2].mean(); far = np.r_[0:n, n + 2:len(e)]
V = [u[:, far].conj().T @ ((1j * g - 1j * g.conj().T) @ up) for g in go]; d = 1 / (E - e[far]); S = lambda i, j: V[i].conj().T @ (d[:, None] * V[j])
iner = [np.linalg.eigvalsh(up.conj().T @ (-(g + g.conj().T) @ up) + S(i, i) + S(i, i).conj().T).tolist() for i, g in enumerate(go)]; mom = [np.linalg.eigvalsh(-1j * (S(i, j) - S(j, i))).tolist() for i, j in ((1, 2), (2, 0), (0, 1))]
g = float(2 * np.mean([(m[1] - m[0]) / 2 for m in mom]) / np.mean(iner)); out = {"first way": a, "second way": {"weight": float(E * R), "next": float(e[n + 2] * R), "one over inertia": iner, "moments": mom, "g": g}}
k = 1e-3; ek = [np.linalg.eigvalsh((rest + (lambda h: h + h.conj().T)(sum(q * np.exp(1j * k * v) for q, v in zip(go, dr)))).toarray())[n] for dr in ((1, 0, 0),)]; out["second way"]["one over inertia from the level at a small wave number"] = float(2 * (ek[0] - E) / k ** 2)
from om_ends import cost
base = {"Kv": cost(-.5, 6., 3.), "Kg": cost(.5, 6., 3.)}; y = np.linalg.qr(w.u[:, :2])[0]; B = lambda **c: (lambda r, p, q: r + sum(p) + sum(q))(*Ends(R, **{**base, **c}).half(f)); h = 1e-4
out["strength M, to first order and by a finite change"] = [float(np.trace(y.conj().T @ (w.T @ ((B(M=6 * (1 + h)) - B(M=6 * (1 - h))) / (2 * h) @ y))).real / 2 * R), float((Worked(Ends(R, **{**base, "M": 6 * (1 + h)}), f).e[:2].mean() - Worked(Ends(R, **{**base, "M": 6 * (1 - h)}), f).e[:2].mean()) / (2 * h) * R)]
json.dump(out, open("check2.json", "w"), indent=1); print(json.dumps(out))
