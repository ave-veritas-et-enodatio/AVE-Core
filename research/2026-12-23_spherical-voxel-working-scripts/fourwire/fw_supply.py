"""Which waves on the contacts are left without weight when the vacuum is filled with something, and what charge an end then has (Q727, Q728); what yes or no is left over (Q731); the shares of the strands (Q732); how many ends can vanish together (Q733).
An end has a strand 1 to 4 and one of four labels: left up, left down, right up, right down. That makes sixteen. A carrier that leaves the supplies as they are stays without weight."""
import itertools, json, math
from fractions import Fraction as F
import numpy as np

one = lambda n, i, j: np.outer(np.eye(n)[i], np.eye(n)[j]).astype(complex); PAULI = [np.array([[0, 1], [1, 0]], complex) / 2, np.array([[0, -1j], [1j, 0]]) / 2, np.diag([.5, -.5]).astype(complex)]; TWO = list(itertools.combinations(range(4), 2))
strand = [(one(4, i, j) + one(4, j, i)) / 2 for i, j in TWO] + [(one(4, i, j) - one(4, j, i)) / 2j for i, j in TWO] + [np.diag([1.] * m + [-m] + [0] * (3 - m)).astype(complex) / math.sqrt(2 * m * (m + 1)) for m in (1, 2, 3)]
hand = lambda h, s: np.kron(np.diag([1., 0] if h == 0 else [0, 1.]), s); CARRIERS = np.array([np.kron(t, np.eye(4)) for t in strand] + [np.kron(np.eye(4), hand(h, s)) for h in (0, 1) for s in PAULI]); KIND = np.array([0] * 15 + [1] * 3 + [2] * 3); E = np.eye(16)
end, pair, mirror = (lambda v, T: T @ v), (lambda m, T: T @ m + m @ T.T), (lambda m, T: T @ m - m @ T)               # how a carrier changes a supply of one end, of two ends, of an end and a mirrored end


def pull(change, supply): v = np.array([change(supply, T).ravel() for T in CARRIERS]); return (v.conj() @ v.T).real


LINK = sum(np.outer(E[4 * a], E[4 * a + 2]) + .4 * np.outer(E[4 * a + 1], E[4 * a + 3]) for a in range(4)); SECOND = pull(mirror, LINK)          # the second supply: left up with right up, left down with right down


def kept(K, strengths):
    """Carriers without weight at these strengths, each as the turn of the ends that it drives."""
    g = np.array(strengths)[KIND]; e, u = np.linalg.eigh(K * np.outer(g, g)); assert not ((e > 1e-9) & (e < 1e-4)).any(), e; return np.tensordot((u[:, e < 1e-9] * g[:, None]).T, CARRIERS, 1)


def read(waves):
    """How many of them push on each other, how many are lights, and whether the ends have the measured charges."""
    c = np.einsum("aij,bjk->abik", waves, waves); c = c - c.transpose(1, 0, 2, 3); M = np.einsum("acij,bcij->ab", c.conj(), c).real; e, v = np.linalg.eigh(M); turn = np.tensordot(v.T, waves, 1); lights, strong = turn[e < 1e-9], turn[e >= 1e-9]          # a light leaves all the others alone
    r = {"carriers left": len(waves), "that push on each other": len(strong), "lights": len(lights), "as measured": False}
    if (len(strong), len(lights)) != (8, 1): return r
    Q = lights[0]; q = np.diag(Q).real.reshape(4, 4); assert np.abs(Q - np.diag(np.diag(Q))).max() < 1e-8; acted = np.abs(strong.reshape(8, 4, 4, 16)).max((0, 2, 3)) > 1e-8; r["strands the eight act on"] = int(acted.sum()); assert acted.sum() == 3
    odd = int(np.nonzero(~acted)[0][0]); r["charges, the largest set to 1/2"] = np.round(q / np.abs(q).max() / 2, 4)[[odd] + [a for a in range(4) if a != odd]].tolist()
    for up, sign in itertools.product((0, 1), (1, -1)):                                           # which label is called up, and which sign plus, is a matter of names
        x = q * sign / max(np.abs(q[odd]).max(), 1e-9); x = x if up == 0 else x[:, [1, 0, 3, 2]]
        if np.abs(x[odd] - [0, -1, 0, -1]).max() < 1e-9 and np.abs(x[acted] - [2 / 3, -1 / 3, 2 / 3, -1 / 3]).max() < 1e-9: r["as measured"] = True; r["charges on the odd strand"], r["charges on the three others"] = (np.round(x[odd], 12) + 0.).tolist(), (np.round(x[acted][0], 12) + 0.).tolist()
    return r


def left_over(rows):
    """The steps of a set of whole-number rows: 1 means that nothing is left over, 2 a yes or no."""
    A = np.array(rows); g = [math.gcd(*[round(abs(np.linalg.det(A[np.ix_(R, C)].astype(float)))) for R in itertools.combinations(range(len(A)), k) for C in itertools.combinations(range(A.shape[1]), k)]) for k in range(1, len(A) + 1)]; return [g[0]] + [b // a for a, b in zip(g, g[1:])]


if __name__ == "__main__":
    rng = np.random.default_rng(727); out = {}
    # ---- Q727: two alike ends on the last strand, right hand, label up ----
    first = pull(pair, np.outer(E[14], E[14])); tries = [read(kept(first * np.exp(rng.normal()) + SECOND, np.exp(rng.uniform(np.log(.2), np.log(2), 3)))) for _ in range(1000)]
    out["Q727"] = {"after the first supply": read(kept(first, (1, 1, 1))), "after both": read(kept(first + SECOND, (1, 1, 1))), "random strengths tried": len(tries), "as measured": sum(r["as measured"] for r in tries)}
    # ---- Q728: every simple supply ----
    simple = [("one end", pull(end, E[i])) for i in range(16)] + [("two alike ends" if i == j else "two unlike ends", pull(pair, np.outer(E[i], E[j]) + np.outer(E[j], E[i]))) for i, j in itertools.combinations_with_replacement(range(16), 2) if (i % 4) // 2 == (j % 4) // 2] + [("an end and a mirrored end" if i != j else "an end with its own mirror", pull(mirror, np.outer(E[i], E[j]))) for i, j in itertools.product(range(16), repeat=2)]
    tally, passed, other = {}, {}, {}
    for name, K in simple:
        r = read(kept(K + SECOND, (1, .7, .8))); key = "%s: %d push on each other, %d light%s, %s" % (name, r["that push on each other"], r["lights"], "" if r["lights"] == 1 else "s", "as measured" if r["as measured"] else "not as measured"); tally[key] = tally.get(key, 0) + 1
        if r["as measured"]: passed[name] = passed.get(name, 0) + 1
        elif r["carriers left"] == 9: x = np.abs(np.array(r["charges, the largest set to 1/2"])); k = "%s: %s on the odd strand, %s on the three others" % (name, sorted(set(x[0].tolist())), sorted(set(x[1:].ravel().tolist()))); other[k] = other.get(k, 0) + 1
    out["Q728"] = {"tried": len(simple), "passed": passed, "tally": tally, "eight strong carriers and one light, but other charges (sizes)": other}
    # ---- Q731: an end on strand a, right hand, label up, is the a-th step; a fifth step turns right up into right down and a sixth into left up; the four strands together undo two of the fifth ----
    strands, link, pairs, single = [1, 1, 1, 1, -2, 0], [0, 0, 0, 0, 0, 1], [0, 0, 0, 2, 0, 0], [0, 0, 0, 1, 0, 0]; steps = {"after a supply of pairs": left_over([strands, link, pairs]), "after a supply of single ends": left_over([strands, link, single]), "with the second supply alone": left_over([strands, link])}
    kinds = [(s, l, m) for s in range(4) for l in (.5, -.5) for m in (1, -1)]; seen = odd = right = 0
    for c in itertools.chain(*[itertools.combinations_with_replacement(kinds, n) for n in range(1, 7)]):
        on = [sum(m for s, _, m in c if s == a) for a in range(4)]; charge = (on[0] + on[1] + on[2]) / 6 - on[3] / 2 + sum(m * l for _, l, m in c)
        if on[0] == on[1] == on[2] and abs(charge) < 1e-9: seen += 1; odd += sum(on) % 2; right += (on[3] - on[0]) % 2 == sum(on) % 2          # full sets of four can go; what is left on the odd strand is the yes or no
    parts = [("photon", 0, 0, 0), ("electron", 1, 1, -1), ("muon", 1, 1, -1), ("neutrinos", 1, 1, 0), ("W", 0, 0, 1), ("Z", 0, 0, 0), ("Higgs", 0, 0, 0), ("charged pion", 0, 0, 1), ("neutral pion", 0, 0, 0), ("proton", 3, 1, 1), ("neutron", 3, 1, 0), ("deuterium nucleus", 6, 0, 1), ("helium-3 nucleus", 9, 1, 2), ("helium-4 nucleus", 12, 0, 2)]
    out["Q731"] = {"steps": steps, "sets of up to six ends that strong carriers and light cannot tell from an empty voxel": seen, "of them with an odd number of ends": odd, "where the yes or no is right": right, "particles tried": len(parts), "fit by the count of ends": sum(e % 2 == h for _, e, h, _ in parts), "do not fit by charge alone": [n for n, _, h, q in parts if q % 2 != h]}
    # ---- Q732 ----
    half = (F(1, 2), F(-1, 2)); out["Q732"] = {"like strands beside the odd one": {n: {"shares": [str(F(1, 2 * n)), str(-half[0])], "charges": [str(F(1, 2 * n) + s) for s in half], "made by a weak twist that draws one end of each label": str(sum(n * (F(1, 2 * n) + s) + s - half[0] for s in half))} for n in range(1, 10)}, "electron and neutrino alone": str(sum(s - half[0] for s in half)), "three quark strands alone": str(sum(3 * (F(1, 6) + s) for s in half))}
    # ---- Q733 ----
    def smallest(with_pairs):
        for n in range(1, 9):
            for c in itertools.combinations_with_replacement(range(16), n):
                on = [sum(i // 4 == a for i in c) for a in range(4)]; lab = [sum(i % 4 == k for i in c) for k in range(4)]; k = (on[3] - on[0]) // 2 if with_pairs else 0
                if k >= 0 and on[0] == on[1] == on[2] == on[3] - 2 * k and lab[0] == lab[1] and lab[2] - 2 * k == lab[3]: return on
    a, b = smallest(False), smallest(True); out["Q733"] = {"smallest set that can vanish, ends on each strand": a, "with the pairs": b, "ends of a proton and of a positron": [3, -1]}
    json.dump(out, open("supply.json", "w"), indent=1); out["Q732"].pop("like strands beside the odd one"); print(json.dumps(out, indent=1))
