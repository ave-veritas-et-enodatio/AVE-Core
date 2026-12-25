"""How hard do marks on the contacts pull the voxels' turns into line, contact by contact? Second order in the marks, at rest, in the balanced four-port medium of section 9AG. Usage: fw_marks.py <points a side> <out json> [lean]
As ca_marks.py of the last step, but with the contacts of the four ports kept apart. Energies in plain hops, for one kind of end and one strand, both spins and both inside states counted.
E = -1/2 sum X_{ip,jq} Tr(m_ip m_jq) over the marks m on the two ends of every contact: voxels i, j and ports p, q; only pairs of different voxels feel a turn."""
import json, sys, time
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, "../cable")
from store_net import E4, G, TZ, hops

N, out = int(sys.argv[1]), sys.argv[2]; M = 4.; Ro, Co, St, Am = hops(1.5); start = time.time()
kind = Ro // 4; port = np.array([int(np.argmax(E4 @ e)) if k == 0 else int(np.argmax(E4 @ -e)) for k, e in zip(kind, St)]); whole = np.where(kind == 0, 1, -1)[:, None] * (E4[port] - E4[0])      # steps in whole repeats
P = np.array(np.meshgrid(*[np.arange(N)] * 3, indexing="ij")).reshape(3, -1).T; ks = (P + (np.array([.31, .17, .23]) if len(sys.argv) > 3 else .5)) / N @ G; Hp = np.zeros((4, len(ks), 8, 8), complex); phase = np.exp(1j * ks @ whole.T) * Am
for p in range(4): s = port == p; np.add.at(Hp[p], (slice(None), Ro[s], Co[s]), phase[:, s])
E, U = np.linalg.eigh(Hp.sum(0) + M * TZ); assert E[:, 3].max() < 0 < E[:, 4].min(); V, C = U[:, :, :4], U[:, :, 4:]; HV, HC = Hp @ V, Hp @ C; on = [slice(0, 4), slice(4, 8)]
bond = [float(np.einsum("kav,kav->", V.conj(), HV[p]).real / len(ks)) for p in range(4)]; assert max(bond) - min(bond) < 1e-3 * abs(bond[0]) or len(sys.argv) > 3          # each contact's hop energy, one strand, both spins
index = lambda q: (((P + q) % N) @ np.array([N * N, N, 1]))


def answer(n):
    """How the filled sea answers marks that change from voxel to voxel with this wave: ends of contacts against ends of contacts."""
    to = index(P[n]); g = 2 / (E[to][:, 4:, None] - E[:, None, :4]) / len(ks); C1, HC1 = C[to].conj().transpose(0, 2, 1), HC[:, to].conj().transpose(0, 1, 3, 2)
    A = np.array([(C1[:, :, o] @ HV[p][:, o] + HC1[p][:, :, o] @ V[:, o]) / 2 for o in on for p in range(4)]).reshape(8, -1); return (A.conj() * g.ravel()) @ A.T


with Pool(4) as pool: X = np.array(pool.map(answer, range(len(P)), chunksize=16))
back = ((-P) % N) @ np.array([N * N, N, 1]); X = (X + X[back].transpose(0, 2, 1)) / 2
own = X.mean(0); own[:4, 4:] = 0; own[4:, :4] = 0; first = np.zeros_like(X); qs = P / N @ G; ph = np.exp(1j * qs @ (E4 - E4[0]).T)       # the two roots on one contact multiplied, first order
for p in range(4): first[:, p, 4 + p] = -bond[p] / 4 * ph[:, p]; first[:, 4 + p, p] = first[:, p, 4 + p].conj()
place = lambda n: ((P[n] + N // 2) % N - N // 2).tolist(); every = np.kron(np.eye(2), np.ones((4, 1))); uneven = np.kron(np.eye(2), np.eye(4) - .25); top = lambda m: np.linalg.eigvalsh(m)[:, -1]; r = {"points a side": N, "one contact's hop energy": bond}
for name, pick in (("one strand built odd, the same on all contacts", lambda m: every.T @ m @ every), ("each port's own strand", lambda m: uneven @ m @ uneven)):
    both, second = top(pick(X - own + first)), top(pick(X - own)); r[name] = {"pull": float(both.max()), "at": place(both.argmax()), "at rest, the same everywhere": float(both[0]), "in second order alone": float(second.max()), "a voxel on itself": float(np.linalg.eigvalsh(pick(own))[-1])}
r["at rest, ends of contacts against ends of contacts"] = (X - own + first)[0].real.round(10).tolist()
r["seconds"] = round(time.time() - start, 1); json.dump(r, open(out, "w"), indent=1); print(json.dumps({k: v for k, v in r.items() if "ends of contacts" not in k}, indent=1))
