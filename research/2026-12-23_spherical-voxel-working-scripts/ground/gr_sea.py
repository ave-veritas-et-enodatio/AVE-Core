"""A second way for Q743 and Q744: the full mean field of a block of 2 x 2 x 2 grains, repeated without end, in which each grain may hold any of its 496 bonds, with or without a direction, in any pattern.
Usage: gr_sea.py <part of the 400 media> <first medium> <media> <times the least strength>
Nothing of the table of orders is used to find the state: the forces enter as one table of 16 x 16 x 16 x 16 numbers. The start is chance. The lowest energy found is held against the least that any state without a direction can have
on the same set of waves. The state is settled by turns: fields from what stands on the grains, then what stands on the grains from the fields, with smaller steps where the forces push back hard."""
import itertools, json, math, sys
import numpy as np
from scipy.optimize import minimize_scalar
from gr_first import SPINS, ways
from gr_settle import TURNS

K = np.array([k for k in itertools.product(np.array([-3, -1, 1, 3]) * math.pi / 8, repeat=3) if k > (0, 0, 0)])                                     # a wave and its opposite tell the same story
FLIP = [np.kron(np.kron(*[np.array([[0, 1], [1, 0]]) if i == j else np.eye(2) for i in (0, 1)]), np.array([[0, 1], [1, 0]]) if j == 2 else np.eye(2)) for j in range(3)]
HOP = [np.kron(FLIP[j], np.kron(np.eye(8), SPINS[j])) for j in range(3)]; H = np.einsum("kj,jab->kab", np.sin(K), np.array(HOP)); BACK = -np.einsum("kj,jab->kab", np.sin(-K), np.array(HOP)).transpose(0, 2, 1); S2 = (np.sin(K) ** 2).sum(1); REST = -8 * np.sqrt(S2).mean()


def sea(h, D):
    """Fill the levels: what stands on each grain, and the hopping's energy a grain."""
    M = np.zeros((len(K), 256, 256), complex); M[:, :128, :128], M[:, 128:, 128:] = H, BACK
    for x in range(8): s = slice(16 * x, 16 * x + 16); t = slice(128 + 16 * x, 144 + 16 * x); M[:, s, s] += h[x]; M[:, t, t] -= h[x].T; M[:, s, t] += D[x]; M[:, t, s] += D[x].conj().T
    e, u = np.linalg.eigh(M); f = u[:, :, :128]; a, b = f[:, :128], f[:, 128:]; hop = np.einsum("kan,kab,kbn->", a.conj(), H, a, optimize=True).real / len(K); hop += np.einsum("kan,kab,kbn->", b.conj(), BACK, b, optimize=True).real / len(K); P = np.einsum("kan,kbn->ab", a, a.conj()) / len(K); Q = np.einsum("kan,kbn->ab", b, b.conj()) / len(K); F = np.einsum("kan,kbn->ab", a, b.conj()) / len(K)          # the wave and its opposite together
    cut = lambda A: np.array([A[16 * x:16 * x + 16, 16 * x:16 * x + 16] for x in range(8)]); rho = (cut(P) + np.eye(16) - cut(Q).transpose(0, 2, 1)) / 2 - np.eye(16) / 2; kap = cut(F); return rho, (kap - kap.transpose(0, 2, 1)) / 2, hop / 16 - REST


if __name__ == "__main__":
    part, begin, media, times = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); rows = []; W = ways(); answer = float((1 / np.sqrt(S2)).mean()); ref = json.load(open("settle_%d.json" % part))["rows"]; T = np.array(list(json.load(open("first_table.json"))["strength of an order for a unit of each force"].values()))
    for i in range(begin, begin + media):
        g = np.array(ref[i]["forces"]); s = T @ g; g = g / -s.min() * times * 2 / answer; s = T @ g; V = 2 * np.tensordot(g, W, 1).reshape(256, 256); V1 = 2 * np.tensordot(g, W, 1).transpose(0, 2, 1, 3).reshape(256, 256); rng = np.random.default_rng([part, i]); TURN = np.eye(256).reshape(16, 16, 256).transpose(1, 0, 2).reshape(256, 256); soft = [np.linalg.inv(np.eye(256) + (lambda e, u: (u * np.maximum(e, 0)) @ u.T)(*np.linalg.eigh(A)) * answer / 2) for A in (V1 @ TURN, V / 2)]; easy = lambda A, X: np.array([(A @ x.ravel()).reshape(16, 16) for x in X])
        fields = lambda r, k: (np.array([(V1 @ q.T.ravel()).reshape(16, 16) for q in r]), np.array([(V @ q.ravel()).reshape(16, 16) / 2 for q in k]))
        a = rng.normal(size=(8, 16, 16)) + 1j * rng.normal(size=(8, 16, 16)); h = .15 * (a + a.conj().transpose(0, 2, 1)); a = rng.normal(size=(8, 16, 16)) + 1j * rng.normal(size=(8, 16, 16)); D = .15 * (a - a.transpose(0, 2, 1)); old = 1e9
        for n in range(120):
            rho, kap, hop = sea(h, D); h2, D2 = fields(rho, kap); E = hop + float(sum(np.einsum("ac,ca->", x, y).real / 2 + np.einsum("ab,ab->", z.conj(), w).real / 2 for x, y, z, w in zip(h2, rho, kap, D2))) / 8; m = .7 if n < 60 else .4; h, D = h + m * easy(soft[0], h2 - h), D + m * easy(soft[1], D2 - D)
            if abs(E - old) < 1e-8 and n > 20: break
            old = E
        def level(m): r = float((m / np.sqrt(S2 + m * m)).mean()) / 2; return 8 * (float((np.sqrt(S2) - S2 / np.sqrt(S2 + m * m)).mean()) + s.min() * r * r)
        bound = min(minimize_scalar(level, bounds=b, method="bounded", options={"xatol": 1e-12}).fun for b in ((1e-6, 3), (.5, 60))); kept = []
        for x in range(8):
            z = np.array([np.concatenate([(1j * (np.kron(t, np.eye(2)) @ rho[x] - rho[x] @ np.kron(t, np.eye(2)))).ravel(), (1j * (np.kron(t, np.eye(2)) @ kap[x] + kap[x] @ np.kron(t, np.eye(2)).T)).ravel()]) for t in TURNS]); sv = np.linalg.svd(np.concatenate([z.real, z.imag], 1), compute_uv=False); kept.append(int((sv < 1e-3).sum()))
        size = np.array([np.linalg.eigvalsh(np.block([[r, k], [k.conj().T, -r.T]])) for r, k in zip(rho, kap)]); rows.append({"medium": [part, i], "first": ref[i]["first"], "energy": float(E), "least without a direction": float(bound), "turns": n, "strands' turns kept on each grain": kept, "held, least and most": [float(abs(size).min()), float(abs(size).max())]}); print(rows[-1], flush=True)
    json.dump({"times": times, "rows": rows}, open("sea_%d_%d.json" % (part, begin), "w"), indent=1)
