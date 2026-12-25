"""Four forces on one grain, one for each way in which two ends can share it: which order comes first? (Q743)
Usage: gr_first.py table | draw <seed> <media>
  table   how each order's strength follows from the four forces, worked on the 120 states of two ends; and how the hopping answers to each order, over all patterns that take turns
  draw    media with four forces from one bell curve: which order comes first
Two ends, sixteen states: strand (4), label (2), spin (2). Like strands and labels means: even in the strands, even in the labels, spin nought; the other three ways are the ones that the exclusion rule leaves."""
import itertools, json, math, sys
import numpy as np

SWAP = lambda n: np.eye(n * n).reshape(n, n, n, n).transpose(0, 1, 3, 2).reshape(n * n, n * n); SPINS = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
PAIRS = {"like strands, like labels, spin 0": (1, 1, -1), "unlike strands, unlike labels, spin 0": (-1, -1, -1), "like strands, unlike labels, spin 1": (1, -1, 1), "unlike strands, like labels, spin 1": (-1, 1, 1)}
LOADS = {"%s, %s, %s" % (a, b, c): (x, y, z) for (a, x), (b, y), (c, z) in itertools.product((("strands alike", 0), ("strands differ", 1)), (("labels alike", 0), ("labels differ", 1)), (("spin 0", 0), ("spin 1", 1)))}


def ways():
    """The four forces as matrices V[a b; c d] on two ends, a and b out, c and d in."""
    out = []
    for signs in PAIRS.values():
        parts = [(np.eye(n * n) + s * SWAP(n)) / 2 for n, s in zip((4, 2, 2), signs)]; P = np.einsum("abcd,efgh,ijkl->aeibfjcgkdhl", *[p.reshape(n, n, n, n) for p, n in zip(parts, (4, 2, 2))]).reshape(16, 16, 16, 16); out.append(P)
    return np.array(out)


def load(kind):
    """One load of each kind: a matrix on the sixteen states."""
    s = np.diag([1., 1, 1, 1]) if kind[0] == 0 else np.diag([1., -1, 0, 0]); l = np.eye(2) if kind[1] == 0 else np.diag([1., -1]); return np.kron(np.kron(s, l), np.eye(2) if kind[2] == 0 else SPINS[2]).astype(complex)


def table():
    """Rows: orders. Columns: forces. The energy of an order is half its strength times its size squared; the size counts pairs and loads alike (see below)."""
    W = ways(); rows = {}
    for i, (name, signs) in enumerate(PAIRS.items()): rows["pairs: " + name] = [float(j == i) for j in range(4)]
    for name, kind in LOADS.items():
        r = load(kind)                                                                             # the ways are odd under a swap of the two ends, so both ways of joining them count: twice
        rows["loads: " + name] = [float((np.einsum("abcd,ca,db->", 2 * V, r, r) / np.trace(r @ r)).real) for V in W]
    return rows


def answers(points=24):
    """The hopping sin(k).sigma, half full: its answer to an order that takes turns with the pattern q, over the answer of the best order there is."""
    k = 2 * math.pi * (np.arange(points) + .5) / points; k = np.stack(np.meshgrid(k, k, k, indexing="ij"), -1).reshape(-1, 3); H = lambda x: np.einsum("ki,iab->kab", np.sin(x), np.array(SPINS)); D = {"spin 0": np.eye(2), "x": SPINS[0], "y": SPINS[1], "z": SPINS[2]}; out = {}; best = (1 / np.linalg.norm(np.sin(k), axis=1)).mean()
    e, u = np.linalg.eigh(H(k))
    for q in [(a, b, c) for a in (0, 1, 2) for b in (0, 1, 2) for c in (0, 1, 2)]:                 # 0, a quarter turn and half a turn from grain to grain
        Q = math.pi * np.array(q) / 2; f, w = np.linalg.eigh(H(k + Q)); f2, w2 = np.linalg.eigh(H(Q - k))
        for name, d in D.items():
            m = np.einsum("kam,ab,kbn->kmn", w.conj(), d, u); a = sum((abs(m[:, i, j]) ** 2 / abs(f[:, i] - e[:, j])).mean() for i, j in ((0, 1), (1, 0)))                                  # filled to empty and back
            p = np.einsum("kam,ab,kbn->kmn", u.conj(), d @ SPINS[1], w2.conj()); b = sum((abs(p[:, i, i]) ** 2 / abs(e[:, i] + f2[:, i])).mean() for i in (0, 1)); out[str((q, name))] = [float(a / best), float(b / best)]
    top = {what: max(v[i] for v in out.values()) for i, what in enumerate(("loads", "pairs"))}; full = {what: {name: [json.loads(k[1:k.index(")") + 1].replace("(", "[").replace(")", "]")) for k, v in out.items() if k.endswith("'%s')" % name) and v[i] > 1 - 1e-9] for name in D} for i, what in enumerate(("loads", "pairs"))}
    return {"largest answer, over the most there can be": top, "patterns with the full answer, in half pi a grain": full}


if __name__ == "__main__":
    if sys.argv[1] == "table": out = {"strength of an order for a unit of each force": table(), "answers": answers()}; json.dump(out, open("first_table.json", "w"), indent=1); print(json.dumps(out, indent=1)[:6000])
    else:
        seed, media = int(sys.argv[2]), int(sys.argv[3]); T = json.load(open("first_table.json"))["strength of an order for a unit of each force"]; names, M = list(T), np.array(list(T.values())); g = np.random.default_rng(seed).normal(size=(media, 4)); s = g @ M.T; k = s.argmin(1); c = np.bincount(k, minlength=len(names)); assert (s.min(1) < 0).all()
        out = {"media": media, "comes first in": {n: int(x) for n, x in zip(names, c)}}; json.dump(out, open("first_%d.json" % seed, "w"), indent=1); print(json.dumps(out, indent=1))
