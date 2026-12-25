"""Q1115 and Q1122, on the four-port net with one electron wave (section 9HA).

Q1115. Two loads that do not feel each other, put on one voxel as a pair (one left half, one right half: what a weight pushes on). How does the trembling of the pair at one voxel go along with that at another? With P the filled sea's one-load matrix it is C(r) = -Tr[O P(r) O P(-r)] (Wick). P comes from the net's own matrices on a grid and a Fourier sum. In a smooth vacuum C falls as 1/r^6: d = 3, 40 dB a decade.

Q1122. The loads' halves meet on the voxel, so one level of the store has to be hit for them to be weightless. The noise of the push that they carry moves that level. To first order in the push's strength g^2, at rest, in the way of counting in which its steady part acts at once:
  - each contact's turn trembles, which weakens the hop by the share C_F <turn^2>/2;
  - a load hands a wave of the push on and takes it back, seen against the filled sea;
  - the steady part of the push between a load and the filled sea.
All three are summed over the waves of the net, with no fit; C_F = 3/4 for two strands. The push's own waves live on the contacts, two for each wave number, and run at light's speed. The same code on the cubic net has to give what section 9HG found another way.
Energies in hbar c/a, a = length of a contact; one hop of the four-port net is 3/4 of that. Usage: fa_net.py pairs | store"""
import json, math, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out")
sys.path.insert(0, os.path.join(HERE, "..", "stuff"))
import st_pairs as sp

TWO = np.eye(2); O4 = np.kron(sp.S[2], TWO)                                                    # on one voxel: + on the part alike at all ports, - on the part that carries the port's direction


# ---- Q1115
def pairs(n):
    """C(r) from voxel A of one cell to all voxels, on an n^3 grid of cells."""
    k = sp.grid(n, "four-port"); P = np.empty((n ** 3, 4, 8), complex); ph = np.exp(-1j * k @ sp.PORTS[0])
    for part in np.array_split(np.arange(n ** 3), 60):
        V = np.linalg.eigh(sp.free(k[part], "four-port"))[1][:, :, :4]; P[part] = np.einsum("kia,kja->kij", V[:, :4], V.conj())
    P[:, :, 4:] *= ph[:, None, None]; R = np.fft.fftn(P.reshape(n, n, n, 4, 8), axes=(0, 1, 2)) / n ** 3      # a phase of the half step is left, it drops out of C
    x = np.stack(np.meshgrid(*[np.fft.fftfreq(n, 1 / n)] * 3, indexing="ij"), -1).reshape(-1, 3) @ sp.PRIM; pos, C = [], []
    for b in (0, 1):
        M = R[..., 4 * b:4 * b + 4].reshape(-1, 4, 4); C.append(-np.real(np.einsum("ij,rjk,kl,ril->r", O4, M, O4, M.conj()))); pos.append(x + b * sp.PORTS[0])
    return np.concatenate(pos), np.concatenate(C)


def fall(n):
    pos, C = pairs(n); r = np.linalg.norm(pos, axis=1); edges = np.geomspace(8, 16, 9); mid, val, low, high = [], [], [], []
    for a, b in zip(edges[:-1], edges[1:]):
        s = (r >= a) & (r < b); y = C[s] * r[s] ** 6; mid.append(float(np.exp(np.log(r[s]).mean()))); val.append(float(y.mean())); low.append(float(y.min())); high.append(float(y.max()))
    p = 6 - np.polyfit(np.log(mid), np.log(val), 1)[0]; near = r[np.argsort(r)[1]]
    smooth = (sp.ROOM["four-port"] / 2) ** 2 / math.pi ** 4                                     # there P(r) = -i alpha.r/(2 pi^2 r^4), so r^6 C = (room of a voxel)^2/pi^4
    return {"power from 8 to 16 contacts, mean over shells": float(p), "scaling dimension d": float(p / 2), "fade, dB a decade": float(20 * (p / 2 - 1)), "r^6 C by shell": dict(zip([round(m, 2) for m in mid], val)), "least and largest in a shell": [min(low), max(high)], "r^6 C in a smooth vacuum": smooth, "nearest neighbour at": float(near)}


# ---- Q1122
def four_port():
    t = .75; T = [t * np.kron(np.array([[1, 0], [0, -1]]), TWO).astype(complex) + t * np.kron(np.array([[0, 1], [1, 0]]), -1j * np.einsum("a,abc->bc", p, sp.S)) for p in sp.PORTS]
    D = sp.PORTS; ring = np.zeros((4, 4, 3))                                                    # ring m: turn on contact l enters with 2i sin(q.ring[m, l])
    for m in range(4):
        a, b, c = [l for l in range(4) if l != m]
        ring[m, a], ring[m, b], ring[m, c] = (D[b] - D[c]) / 2, (D[c] - D[a]) / 2, (D[a] - D[b]) / 2
    return {"kinds": 2, "size": 4, "links": [(0, 1, D[l], T[l]) for l in range(4)], "store": t * 4 * O4, "flip": O4, "ring": ring, "prim": sp.PRIM, "hop": t}


def cubic(r=1.):
    al = [np.kron(sp.S[0], s) for s in sp.S]; be = np.kron(sp.S[2], TWO); e = np.eye(3); ring = np.zeros((3, 3, 3))
    for m in range(3):                                                                         # face across m: turns on b and c
        b, c = (m + 1) % 3, (m + 2) % 3; ring[m, c], ring[m, b] = e[b] / 2, -e[c] / 2
    return {"kinds": 1, "size": 4, "links": [(0, 0, e[j], al[j] / 2j - r / 2 * be) for j in range(3)], "store": 3 * r * be, "flip": be, "ring": ring, "prim": np.eye(3), "hop": 1.}


def matrix(net, k):
    s, K = net["size"], net["kinds"]; H = np.zeros((len(k), K * s, K * s), complex)
    for X in range(K): H[:, X * s:(X + 1) * s, X * s:(X + 1) * s] += net["store"]
    for X, Y, d, T in net["links"]:
        p = np.exp(1j * k @ d)[:, None, None]; H[:, X * s:(X + 1) * s, Y * s:(Y + 1) * s] += p * T; H[:, Y * s:(Y + 1) * s, X * s:(X + 1) * s] += np.conj(p) * T.conj().T
    return H


def grip(net, q):
    """What one unit of turn on contact l does to a load that goes from wave number q to rest: matrices (l, q, i, j), and with it the part at second order."""
    s, K = net["size"], net["kinds"]; V = np.zeros((len(net["links"]), len(q), K * s, K * s), complex)
    for l, (X, Y, d, T) in enumerate(net["links"]):
        p = np.exp(.5j * q @ d)[:, None, None]; V[l][:, X * s:(X + 1) * s, Y * s:(Y + 1) * s] += 1j * p * T; V[l][:, Y * s:(Y + 1) * s, X * s:(X + 1) * s] += -1j * np.conj(p) * T.conj().T
    return V


def shift(net, n):
    """The three parts per C_F g^2, as a number in front of the flip between the halves at rest, in hbar c/a."""
    q = (np.stack(np.meshgrid(*[np.arange(n)] * 3, indexing="ij"), -1).reshape(-1, 3) + .5) / n * 2 * np.pi @ np.linalg.inv(net["prim"]).T
    s, K, L = net["size"], net["kinds"], net["links"]; nl = len(L); room = abs(np.linalg.det(net["prim"]))
    d = np.array([x[2] for x in L]); C = room / (np.einsum("la,lb->ab", d, d)[0, 0])                # store of a contact: C sum (d.E)^2 = room E^2
    curl = np.zeros((len(q), len(net["ring"]), nl), complex)
    for m in range(len(net["ring"])):
        for l in range(nl):
            if np.any(net["ring"][m, l]): curl[:, m, l] = 2j * np.sin(q @ net["ring"][m, l])
    probe = 1e-4 * np.array([[.3, -.5, .81]]); c0 = np.stack([[2j * np.sin(probe[0] @ net["ring"][m, l]) if np.any(net["ring"][m, l]) else 0 for l in range(nl)] for m in range(len(net["ring"]))])
    top = np.linalg.eigvalsh(c0.conj().T @ c0)[-1] / (probe[0] @ probe[0])                      # makes long waves of the push run at light's speed
    w2, e = np.linalg.eigh(np.einsum("qml,qmk->qlk", curl.conj(), curl) / top); w = np.sqrt(w2[:, -2:]); e = e[:, :, -2:]
    H0 = matrix(net, np.zeros((1, 3)))[0]; ev, W = np.linalg.eigh(H0); zero = W[:, np.abs(ev) < 1e-9]; F = np.kron(np.eye(K), net["flip"]); f0 = zero.conj().T @ F @ zero
    E, U = np.linalg.eigh(matrix(net, q)); sg = np.sign(E)
    out, alike, rest = {}, 0., 0.
    # 1. trembling turns
    turn = np.einsum("qla,qa->l", np.abs(e) ** 2, 1 / (2 * C * w)) / len(q); S1 = np.zeros_like(H0)
    for l, (X, Y, _, T) in enumerate(L): S1[X * s:(X + 1) * s, Y * s:(Y + 1) * s] -= turn[l] / 2 * T; S1[Y * s:(Y + 1) * s, X * s:(X + 1) * s] -= turn[l] / 2 * T.conj().T
    # 2. a wave handed on and taken back: from rest to q and back
    V = grip(net, q); S2 = np.zeros_like(H0)
    for a in range(2):
        G = np.einsum("ql,lqij->qij", e[:, :, a], V); M = np.einsum("qij,qjn->qin", G, U); S2 -= np.einsum("qin,qn,qjn->ij", M, sg / (np.abs(E) + w[:, a, None]) / (2 * C * w[:, a, None]), M.conj()) / len(q)
    # 3. the steady part: half the push between two places times the filled sea's one-load matrix between them, summed over the second place; hence the push at -q
    B = np.zeros((len(q), K, K), complex)
    for X, Y, dl, _ in L: p = np.exp(1j * q @ dl); B[:, X, X] += 1; B[:, Y, Y] += 1; B[:, X, Y] -= p; B[:, Y, X] -= p.conj()
    B = np.conj(np.linalg.inv(B)) / C; Sg = np.einsum("qin,qn,qjn->qij", U, sg, U.conj()); S3 = .5 * (np.repeat(np.repeat(B, s, 1), s, 2) * Sg).mean(0)
    for name, x in (("trembling turns", S1), ("a wave handed on and taken back", S2), ("the steady part", S3)):
        m = zero.conj().T @ x @ zero; c = np.real(np.trace(m @ f0) / np.trace(f0 @ f0)); same = np.real(np.trace(m)) / len(f0); left = np.abs(m - c * f0 - same * np.eye(len(f0))).max()
        out[name] = float(c); alike += same; rest = max(rest, left)                                # what lifts all four waves alike moves the zero of energy and is no weight
    out["all"] = sum(out.values()); out["lifts all four waves alike"] = float(alike); out["neither, from a grid that is not as even as the net"] = float(rest); out["mean square turn of a contact"] = float(turn.mean()); out["no-divergence check"] = float(np.abs(np.einsum("qla,ql->qa", e, sum_grad(net, q)[:, :, 0].conj())).max())
    return out


def sum_grad(net, q):
    """What a lengthwise turn looks like: potential 1 on the first kind of voxel."""
    g = np.zeros((len(q), len(net["links"]), net["kinds"]), complex)
    for l, (X, Y, d, _) in enumerate(net["links"]): g[:, l, Y] += np.exp(.5j * q @ d); g[:, l, X] -= np.exp(-.5j * q @ d)
    return g


def endless(f, ns):
    v = [f(n) for n in ns]; r = (ns[-1] / ns[-2]) ** 2
    return {k: v[-1][k] + (v[-1][k] - v[-2][k]) / (r - 1) for k in v[-1]}, {n: x["all"] for n, x in zip(ns, v)}


if __name__ == "__main__":
    what = sys.argv[1]; t0 = time.time()
    if what == "pairs": out = {"grid %d" % n: fall(n) for n in (36, 56)}
    else:
        e2 = 4 * math.pi / 137.035999; c, g = endless(lambda n: shift(cubic(), n), (12, 18, 26)); old = json.load(open(os.path.join(HERE, "..", "noise", "out", "net_turns.json")))["m=1e-05 way=F nx=80 ny=8"]["energy at rest added, in units 1/hop"]
        out = {"cubic net, per g^2 C_F": c, "grids ": g, "the same from section 9HG, another way (light, weight nought)": old / e2}
        c, g = endless(lambda n: shift(four_port(), n), (10, 14, 20)); out["four ports, hbar c/a per g^2 C_F"] = c; out["grids"] = g; out["four ports, hops per g^2 C_F"] = c["all"] / .75
    print(json.dumps(out, indent=1), "%.0fs" % (time.time() - t0)); json.dump(out, open(os.path.join(OUT, "net_%s.json" % what), "w"), indent=1)
