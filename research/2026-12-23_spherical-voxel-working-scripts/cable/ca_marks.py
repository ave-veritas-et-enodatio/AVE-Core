"""How hard do marks on the strands pull the voxels' turns into line? Second order in the marks, at rest, in the balanced four-port medium of section 9AG. Usage: ca_marks.py <points a side> <out json> [lean]
Energies in plain hops, for one kind of quark and one strand, both spins and both inside states counted. E = -1/2 sum_ij X_ij Tr(m_i m_j) over voxels i, j; only pairs of different voxels feel a turn.
The points lie off the middle, where the wave has no weight. Steps are counted in whole repeats, so everything repeats with the zone. With "lean" the points are those of the small blocks in ca_check.py."""
import json, sys, time
import numpy as np
from store_net import E4, G, TZ, hops

N, out = int(sys.argv[1]), sys.argv[2]; S, M = 1.5, 4.0; Ro, Co, St, Am = hops(S); start = time.time()
kind = Ro // 4; port = np.array([int(np.argmax(E4 @ e)) if k == 0 else int(np.argmax(E4 @ -e)) for k, e in zip(kind, St)]); sign = np.where(kind == 0, 1, -1); whole = sign[:, None] * (E4[port] - E4[0])        # steps in whole repeats
P = np.array(np.meshgrid(*[np.arange(N)] * 3, indexing="ij")).reshape(3, -1).T; ks = (P + (np.array([.31, .17, .23]) if len(sys.argv) > 3 else .5)) / N @ G; Hh = np.zeros((len(ks), 8, 8), complex); np.add.at(Hh, (slice(None), Ro, Co), np.exp(1j * ks @ whole.T) * Am); H = Hh + M * TZ
E, U = np.linalg.eigh(H); assert E[:, 3].max() < 0 < E[:, 4].min(); V, C = U[:, :, :4], U[:, :, 4:]; HV, HC = Hh @ V, Hh @ C; on = [slice(0, 4), slice(4, 8)]; tz = np.array([1., 1, -1, -1])
bond = float(np.einsum("kav,kav->", V.conj(), HV).real / len(ks) / 4)                             # one contact's hop energy, one strand, both spins
WAYS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]; ph = np.exp(1j * ks @ (E4 - E4[0]).T)     # exp(ik.a_p) for each port


def through(shifted, k):
    """The extra hop through a voxel, for each voxel kind and way: phase out of one neighbor times phase into the other, both orders."""
    f = np.zeros((2, 3, len(ks)), complex)
    for a in (0, 1):
        into, away = (ph[k], ph[shifted].conj()) if a == 0 else (ph[k].conj(), ph[shifted])
        for x, pairs in enumerate(WAYS):
            for p, q in pairs: f[a, x] += away[:, p] * into[:, q] + away[:, q] * into[:, p]
    return f


index = lambda q: (((P + q) % N) @ np.array([N * N, N, 1])); everyone = np.arange(len(ks)); hop = np.zeros((len(P), 2, 2), complex); way = np.zeros((len(P), 6, 6), complex)
for n, q in enumerate(P):
    to = index(q); g = 2 / (E[to][:, 4:, None] - E[:, None, :4]) / len(ks); C1, HC1 = C[to].conj().transpose(0, 2, 1), HC[to].conj().transpose(0, 2, 1)
    A = [(C1[:, :, o] @ HV[:, o] + HC1[:, :, o] @ V[:, o]) / 2 for o in on]; B = [C1[:, :, o] @ (tz[None, :, None] * V[:, o]) for o in on]
    for a in (0, 1):
        for b in (0, 1): hop[n, a, b] = (A[a].conj() * A[b] * g).sum()
    f = through(to, everyone); w = [[(B[a].conj() * B[b] * g).sum((1, 2)) for b in (0, 1)] for a in (0, 1)]
    for a in (0, 1):
        for b in (0, 1): way[n, 3 * a:3 * a + 3, 3 * b:3 * b + 3] = np.einsum("xk,yk,k->xy", f[a].conj(), f[b], w[1 - a][1 - b])      # a voxel of one kind has neighbors of the other
back = ((-P) % N) @ np.array([N * N, N, 1]); hop = (hop + hop[back].transpose(0, 2, 1)) / 2; way = (way + way[back].transpose(0, 2, 1)) / 2
own = hop.mean(0); own = np.diag(np.diag(own)); ownway = way.mean(0); ownway[:3, 3:] = 0; ownway[3:, :3] = 0
first = np.zeros_like(hop); qs = P / N @ G; first[:, 0, 1] = -bond / 4 * np.exp(1j * qs @ (E4 - E4[0]).T).sum(1); first[:, 1, 0] = first[:, 0, 1].conj()       # the two roots on one contact multiplied, first order
even = np.kron(np.eye(2), np.eye(3) - 1 / 3); top = lambda m: np.linalg.eigvalsh(m)[:, -1]; second, both, ways = top(hop - own), top(hop - own + first), top(even @ (way - ownway) @ even)
place = lambda n: ((P[n] + N // 2) % N - N // 2).tolist()
r = {"points a side": N, "one contact's hop energy": bond, "unlike strands": {"pull in second order alone": [float(second.max()), place(second.argmax())], "with the product of the roots": [float(both.max()), place(both.argmax())], "at rest, the same everywhere": float(both[0]), "a voxel on itself": own.diagonal().real.tolist()}, "own way": {"pull": [float(ways.max()), place(ways.argmax())], "at rest, the same everywhere": float(ways[0]), "a voxel on itself": float(np.linalg.eigvalsh(even @ ownway @ even)[-1])}}
G2 = []                                                                                           # what one extra hop from a voxel to the next but one would give in first order
dens = np.einsum("kav,a,kav->k", V[:, :4].conj(), tz, V[:, :4]).real
for p in range(4):
    for q in range(4):
        if p != q: G2.append(float((dens * np.exp(1j * ks @ (E4[p] - E4[q]))).mean().real))
r["hop between second neighbors, one strand"] = [min(G2), max(G2)]; r["seconds"] = round(time.time() - start, 1); json.dump(r, open(out, "w"), indent=1); print(json.dumps(r, indent=1))
