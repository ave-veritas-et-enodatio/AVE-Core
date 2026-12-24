"""The grain of two waves on the four-port net: voxel and gap are one medium slipped by one step of its grain.
Lengths in grain steps inside the code and in voxel radii in every output; levels in v/R; R = A/4 with A the edge of the cube that repeats.
Usage: pa_net.py sides <A> <strength> <shape> | share <A> <strength> | misfit <A> <strength> | hands <A> <strength> | groups <A> <strength> <shape> | curve <A> <strength>
`sides` takes equal shares, `share` takes 0.48 and 0.46. Each writes <arguments>.json here.
Added after the lines were fixed: `misfit` takes an A whose half is even, so that the shift no longer fits;
`hands <A> <strength>` gives the top speeds of the two hands for both starts; `groups <A> <strength> <shape>` gives, for the four waves that the half step along the body diagonal multiplies by +i and the four it multiplies by -i,
the product of the three speeds, whose sign is the hand, and the speeds along the three best axes; `curve <A> <strength>` gives the weight at many shares, for the picture."""
import json, math, os, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import eigsh

HERE = os.path.dirname(os.path.abspath(__file__))
ONE = np.eye(3, dtype=int)


def bump(X, shape):
    """The function whose zero is the boundary, and its slope, at angles X."""
    c, s, c3, s3 = np.cos(X), np.sin(X), np.cos(3 * X), np.sin(3 * X); f = c.prod(1) - s.prod(1); g = np.empty_like(X)
    for i in range(3):
        j, k = (i + 1) % 3, (i + 2) % 3; g[:, i] = -s[:, i] * c[:, j] * c[:, k] - c[:, i] * s[:, j] * s[:, k]
    terms = {1: [], 2: [(0, .25), (1, .25), (2, .25)], 3: [(0, .3)]}[shape]
    for i, w in terms:
        j, k = (i + 1) % 3, (i + 2) % 3
        f = f + w * (c3[:, i] * c[:, j] * c[:, k] + s3[:, i] * s[:, j] * s[:, k])
        g[:, i] += w * 3 * (-s3[:, i] * c[:, j] * c[:, k] + c3[:, i] * s[:, j] * s[:, k])
        g[:, j] += w * (-c3[:, i] * s[:, j] * c[:, k] + s3[:, i] * c[:, j] * s[:, k])
        g[:, k] += w * (-c3[:, i] * c[:, j] * s[:, k] + s3[:, i] * s[:, j] * c[:, k])
    return f, g


class Slipped:
    def __init__(self, A, strength=1., shape=1, start=None):
        self.A, self.g, self.R, self.N = A, strength, A / 4., A ** 3; x = np.arange(A)
        self.x = np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3); self.black = (-1.) ** self.x.sum(1)
        self.start = start if start is not None else (.25 if (A // 2) % 4 == 1 else .75) if (A // 2) % 2 else .5
        self.f, slope = bump(2 * math.pi * (self.x + self.start) / A, shape); self.len = np.linalg.norm(slope, axis=1) * 2 * math.pi / A
        self.sign = [np.ones(self.N), (-1.) ** self.x[:, 0], (-1.) ** (self.x[:, 0] + self.x[:, 1])]
        self.hop = [sp.csr_matrix((self.sign[i], (np.arange(self.N), self.at(self.x + ONE[i]))), (self.N, self.N)) for i in range(3)]
        self.turn = 1j ** (self.x.sum(1) % 4)                                                     # makes every hop real

    def at(self, y): return ((y[:, 0] % self.A) * self.A + y[:, 1] % self.A) * self.A + y[:, 2] % self.A

    def side(self, c=0.):
        """+1 inside voxels, -1 in gaps, changing evenly over one step."""
        with np.errstate(divide="ignore", invalid="ignore"): d = np.where(self.len > 1e-9, 2 * (self.f - c) / self.len, np.sign(self.f - c) * 9)
        return np.clip(d, -1, 1)

    def share(self, c=0.): return float((1 + self.side(c)).mean() / 2)

    def at_share(self, want):
        a, b = -.5, .5
        for _ in range(60):
            m = (a + b) / 2; a, b = (m, b) if self.share(m) > want else (a, m)
        return (a + b) / 2

    def H(self, c=0., q=(0, 0, 0)):
        h = [t * np.exp(1j * p) for t, p in zip(self.hop, q)]; return (sum(t - t.conj().T for t in h) / 2j + sp.diags(self.g * self.black * self.side(c))).tocsr()

    def low(self, c=0., want=20):
        """The levels nearest nought at the middle, and their waves. Worked with real numbers."""
        U = sp.diags(self.turn); K = (U.conj().T @ self.H(c) @ U).tocsr(); assert abs(K.imag).max() < 1e-12
        K = K.real.tocsc(); v0 = np.random.default_rng(1).normal(size=self.N)
        e, u = eigsh(K, want, sigma=1.234e-4, which="LM", v0=v0, ncv=80, tol=0); o = np.argsort(abs(e)); assert abs(K @ u - u * e).max() < 1e-9
        return e[o], (self.turn[:, None] * u[:, o])

    def shift(self, half=None):
        """Half a repeat along each axis, as that many single steps with their signs; and the three together."""
        y, z = self.x[:, 1], self.x[:, 2]; sign = [(-1.) ** (y + z), (-1.) ** z, np.ones(self.N)]; out = []
        for i in range(3):
            one = sp.csr_matrix((sign[i], (np.arange(self.N), self.at(self.x - ONE[i]))), (self.N, self.N)); m = sp.identity(self.N, format="csr")
            for _ in range(half or self.A // 2): m = one @ m
            out.append(m)
        return out + [out[0] @ out[1] @ out[2]]


def eight(e, R):
    near = np.sort(e[:8]); return {"eight levels, v/R": (near * R).tolist(), "weight, half their spread, v/R": float(near[-1] - near[0]) / 2 * R, "their common shift, v/R": float(near.mean()) * R, "next level, v/R": float(np.sort(abs(e))[8]) * R}


def sides(A, g, shape):
    s = Slipped(A, g, shape); e, u = s.low(); u8 = u[:, :8]; H = s.H(); S = s.shift(); out = {"grains in a radius": s.R, "strength": g, "shape": shape, "share": s.share(), **eight(e, s.R)}
    out["the medium changes under each shift by"] = [float(abs(m @ H @ m.T - H).max()) for m in S]
    V = [u8.conj().T @ ((h + h.T) / 2 @ u8) for h in s.hop]; c2 = [float(np.trace(v @ v).real / 8) for v in V]; hand = -1j * V[0] @ V[1] @ V[2] / math.sqrt(c2[0] * c2[1] * c2[2]); m = u8.conj().T @ (S[3] @ u8)
    ph = np.trace(hand.conj().T @ m) / 8; out["top speed along each axis, v"] = [math.sqrt(c) for c in c2]
    out["hand squared misses one by"] = float(abs(hand @ hand - np.eye(8)).max()); out["fixed phase, size and angle over pi"] = [abs(ph), float(np.angle(ph) / math.pi)]; out["half step misses the hand by"] = float(abs(m - ph / abs(ph) * hand).max())
    low = np.linalg.eigvals(m); out["what the shift does to the eight, angles over pi"] = sorted(np.round(np.angle(low) / math.pi, 6).tolist()); anti = [m2 for m2 in (u8.conj().T @ (S[i] @ u8) for i in range(3))]
    out["shifts along two axes trade places with a minus, miss"] = float(max(abs(anti[i] @ anti[j] + anti[j] @ anti[i]).max() for i, j in ((0, 1), (0, 2), (1, 2)))); return out


def share(A, g):
    s = Slipped(A, g); rows = []
    for w in (.48, .46):
        c = s.at_share(w); e, u = s.low(c); r = eight(e, s.R); a = np.abs(np.sort(e[:8])) * s.R; rows.append({"share": s.share(c), **r, "largest less smallest of the eight sizes": float(a.max() - a.min()), "above nought": int((e[:8] > 0).sum()), "weight for each unit of share": r["weight, half their spread, v/R"] / abs(.5 - s.share(c))})
    return {"grains in a radius": s.R, "strength": g, "rows": rows}


def hands(A, g):
    """The four waves that a half step along the body diagonal multiplies by one phase are one hand, the other four the other. Their top speeds, along a cube axis."""
    out = {"grains in a radius": A / 4., "strength": g}
    usual = Slipped(A, g).start
    for name, start in (("grain starts as in the lines", usual), ("grain starts at the mirror", 1 - usual)):
        s = Slipped(A, g, 1, start); e, u = s.low(); u8 = u[:, :8]; m = u8.conj().T @ (s.shift()[3] @ u8); w, z = np.linalg.eig(m); sp1 = []
        for sg in (1, -1):
            q, _ = np.linalg.qr(z[:, np.sign(w.imag) == sg]); v = q.conj().T @ (u8.conj().T @ ((s.hop[0] + s.hop[0].T) / 2 @ (u8 @ q))); sp1.append(float(np.sqrt(np.trace(v @ v).real / 4)))
        out[name] = {**eight(e, s.R), "top speeds of the two hands, v": sp1, "they differ by": abs(sp1[0] - sp1[1]) / (sum(sp1) / 2)}
    return out


def groups(A, g, shape):
    s = Slipped(A, g, shape); e, u = s.low(); u8 = u[:, :8]; m = u8.conj().T @ (s.shift()[3] @ u8); w, z = np.linalg.eig(m); out = {"grains in a radius": s.R, "strength": g, "shape": shape, "what the half step multiplies by, largest miss of +i or -i": float(np.minimum(abs(w - 1j), abs(w + 1j)).max())}
    for name, sg in (("times +i", 1), ("times -i", -1)):
        q, _ = np.linalg.qr(z[:, np.sign(w.imag) == sg]); V = [q.conj().T @ (u8.conj().T @ ((h + h.T) / 2 @ (u8 @ q))) for h in s.hop]; G = np.array([[np.trace(a @ b).real / 4 for b in V] for a in V]); P = V[0] @ V[1] @ V[2]; p = np.trace(P) / 4
        out[name] = {"waves": q.shape[1], "product of the three speeds, over i": float((p / 1j).real), "how far it is from one number for all four": float(abs(P - p * np.eye(4)).max()), "speeds along the three best axes, v": np.sqrt(np.linalg.eigvalsh(G)).tolist()}
    return out


def curve(A, g):
    s = Slipped(A, g); rows = []
    for w in np.arange(.44, .5601, .01):
        c = 0. if abs(w - .5) < 1e-9 else s.at_share(w); r = eight(s.low(c)[0], s.R); rows.append([s.share(c), r["weight, half their spread, v/R"]])
    return {"grains in a radius": s.R, "strength": g, "share and weight, v/R": rows}


def misfit(A, g):
    out = {"grains in a radius": A / 4., "strength": g, "by where the grain starts": {}}
    for start in (0., .25, .5):
        s = Slipped(A, g, 1, start); e, _ = s.low(); out["by where the grain starts"][str(start)] = {"share": s.share(), **eight(e, s.R)}
    return out


if __name__ == "__main__":
    a = sys.argv[1:]; r = globals()[a[0]](*[float(x) if "." in x else int(x) for x in a[1:]])
    json.dump(r, open(os.path.join(HERE, "_".join(a) + ".json"), "w"), indent=1); print("_".join(a), json.dumps(r))
