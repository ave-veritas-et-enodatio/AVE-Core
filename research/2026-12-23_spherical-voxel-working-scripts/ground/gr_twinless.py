"""Added after: the same question for a sea of both hands without twins. Left ends carry the left label, right ends the right label, each hand has one two-part wave and nothing else at low energy, and the medium is alike in a mirror.
Usage: gr_twinless.py table | draw <seed> <media>
Two ends on a grain can now share it in eight ways (four for two of one hand, four for one of each), and two left ends can change into two right ones in two ways: ten numbers, drawn from one bell curve.
Orders without a direction that hold a wave at rest: pairs of one hand, and links between the hands (an end with a mirrored end of the other hand). A load of one hand holds nothing here, because there is no twin to join.
The hopping answers alike to all of them: each opens the full gap 2M where v|k| was."""
import json, sys
import numpy as np

N = 32; SHAPE = (2, 4, 2, 2)                                                                       # hand, strand, label, spin
NUMBERS = ["one hand: like strands, like labels, spin 0", "one hand: unlike, unlike, spin 0", "one hand: like, unlike, spin 1", "one hand: unlike, like, spin 1", "both hands: like strands, spin 0", "both hands: like strands, spin 1", "both hands: unlike strands, spin 0", "both hands: unlike strands, spin 1", "left pair into right pair, unlike, unlike, spin 0", "left pair into right pair, like, unlike, spin 1"]


def forces():
    """The ten numbers' matrices V[a b; c d], odd under a swap of the two ends, each with largest value one."""
    one = np.eye(N * N).reshape(SHAPE * 4); swap = lambda T, i: np.swapaxes(T, i, i + 4); half = lambda T, i, s: (T + s * swap(T, i)) / 2; hands = np.arange(2)
    h1, h2 = np.ix_(hands, hands)[0].ravel(), hands; same = np.einsum("ae->ae", np.eye(2)); keep = lambda T, S: T * S[:, None, None, None, :, None, None, None, None, None, None, None, None, None, None, None]; out = []
    for s, l, z in ((1, 1, -1), (-1, -1, -1), (1, -1, 1), (-1, 1, 1)): out.append(half(half(half(keep(one, same), 1, s), 2, l), 3, z))
    for s, z in ((1, -1), (1, 1), (-1, -1), (-1, 1)): T = half(half(keep(one, 1 - same), 1, s), 3, z); T = (T - np.transpose(T, (4, 5, 6, 7, 0, 1, 2, 3, 8, 9, 10, 11, 12, 13, 14, 15))) / 2; out.append(T)
    for k in (1, 2): out.append(out[k][::-1, :, :, :, ::-1])
    return np.array([T.reshape(N, N, N, N) for T in out])


def link(d): O = np.zeros((8, 8)); return np.kron(np.block([[O, d], [d.conj().T, O]]), np.eye(2))


ORDERS = ["like pairs", "unlike pairs, the hands in step", "unlike pairs, the hands opposed", "links, strands alike, first kind", "links, strands alike, second kind", "links, strands differ, first kind", "links, strands differ, second kind"]


def table():
    V = forces(); assert all(abs(v + v.transpose(1, 0, 2, 3)).max() < 1e-12 and abs(v - v.transpose(2, 3, 0, 1)).max() < 1e-12 for v in V); eps = np.array([[0, 1.], [-1, 0]]); J = np.kron(np.array([[0, 1.], [-1, 0]]), np.eye(2)); up = np.diag([1., 0]); rows = {}
    pair = lambda k: [float(np.einsum("ab,abcd,cd->", k.conj(), v, k).real / np.einsum("ab,ab->", k.conj(), k).real) for v in V]; load = lambda r: [float(np.einsum("abcd,ca,db->", 2 * v, r, r).real / np.trace(r @ r).real) for v in V]
    like = np.kron(np.kron(np.kron(np.diag([0., 1]), np.diag([0, 0, 0, 1.])), up), eps); rows["like pairs"] = pair(like)
    for name, s in (("unlike pairs, the hands in step", 1), ("unlike pairs, the hands opposed", -1)): rows[name] = pair(np.kron(np.kron(np.kron(np.diag([1., s]), J), eps), eps))
    for name, S in (("strands alike", np.eye(4)), ("strands differ", np.diag([1., -1, 0, 0]))):
        for kind, f in (("first", 1), ("second", 1j)): rows["links, %s, %s kind" % (name, kind)] = load(link(f * np.kron(S, np.eye(2))))
    return rows


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "table": t = table(); json.dump({"numbers": NUMBERS, "strength of an order for a unit of each number": t}, open("twinless_table.json", "w"), indent=1); [print(k, np.round(v, 4).tolist()) for k, v in t.items()]
    if what == "draw":
        seed, media = int(sys.argv[2]), int(sys.argv[3]); t = json.load(open("twinless_table.json"))["strength of an order for a unit of each number"]; T = np.array([t[n] for n in ORDERS]); s = np.random.default_rng(seed).normal(size=(media, 10)) @ T.T; k = s.argmin(1); some = s.min(1) < 0
        out = {"media": media, "nothing gathers": int((~some).sum()), "comes first in": {n: int((some & (k == i)).sum()) for i, n in enumerate(ORDERS)}}; json.dump(out, open("twinless_draw_%d.json" % seed, "w"), indent=1); print(json.dumps(out, indent=1))
