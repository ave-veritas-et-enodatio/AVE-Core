"""An electron, its own field to first order, and a box of voxels that repeats. Used by st_uneven.py and the other st_ scripts for boxes.

Voxels: the bubbles round corners thrown at random (as in clear/cl_net.py), cubes, Kelvin's cells, or a box and its mirror image. Lengths in s, the side of a cube with
the mean room; levels in beats, hbar c/s.
Light: one number a on each wall, the line integral of its field from middle to middle. Stores: wall area/gap, seam length/triangle. All its rates in the box.
Electron: rule 2, H = [[P, W], [W, -P]]: a half steps across a wall with -(i/2) area (n.spin), the halves are tied by (r/2) area/gap times (here less there).
A line of light a on a wall turns the step across it by exp(i e a). Everything below is per e^2.

  steady   (1/2) V_ij S_ij               V: the voltage of one count, S: plus one on the empty levels, minus one on the filled ones
  link     -(1/2) <a^2> H on each wall
  moving   sum over light's waves v and levels n:  M_v |n> <n| M_v+ / (2 w_v) / (E - E_n -+ w_v), minus for empty levels and plus for filled ones

push(box, r) gives these between the four even waves (k = 0) and, with a small twist of phase, on the lowest waves: the push on the weight, on the level of one half
against the other, and on the step."""
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import numpy as np                                                                                            # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "flowing_net"))
import fn_common as fn                                                                                        # noqa: E402

E2 = 4 * np.pi / 137.035999
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
T0, TX, TZ = np.eye(2), np.array([[0, 1.0], [1, 0]]), np.diag([1.0, -1.0])
TY = np.array([[0, -1j], [1j, 0]])


def foam(pts, side):
    """bubbles round given corners"""
    net = fn.blocks(pts, side)
    a, b = net["e_ends"].T
    gap, area = net["len"], net["dual_area"]
    room = np.zeros(net["n"])
    np.add.at(room, a, area * gap / 6)
    np.add.at(room, b, area * gap / 6)
    assert abs(room.sum() / side ** 3 - 1) < 1e-9
    curl = net["ring"].T.toarray()
    grad = net["end"].toarray()
    assert abs(curl @ grad).max() < 1e-12
    return finish(dict(a=a, b=b, dir=net["e_vec"] / gap[:, None], gap=gap, area=area, room=room, curl=curl, grad=grad, seam=net["dual_len"] / net["area"], side=side, x=pts))


def bubbles(n, seed, base=77000):
    """n bubbles as they fell, one cube of side 1 each on the mean"""
    pts, side = fn.throw(n, base + 1000 * n + seed)
    return foam(pts, side)


def mirrored(box):
    return foam(box["x"] * [-1, 1, 1] % box["side"], box["side"])


def kelvin(m):
    """2 m^3 of Kelvin's cells"""
    g = np.stack(np.meshgrid(*[np.arange(m)] * 3, indexing="ij"), -1).reshape(-1, 3)
    c = 2 ** (1 / 3)
    return foam((np.vstack([g, g + 0.5]) + 0.1234) * c, m * c)


def cubes(m):
    idx = np.arange(m ** 3).reshape(m, m, m)
    N = m ** 3
    a = np.tile(np.arange(N), 3)
    b = np.concatenate([np.roll(idx, -1, ax).ravel() for ax in range(3)])
    d = np.repeat(np.eye(3), N, 0)
    grad = np.zeros((3 * N, N))
    grad[np.arange(3 * N), a] -= 1
    grad[np.arange(3 * N), b] += 1
    rows = []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        R = np.zeros((N, 3 * N))
        here, ni, nj = idx.ravel(), np.roll(idx, -1, i).ravel(), np.roll(idx, -1, j).ravel()
        k = np.arange(N)
        R[k, i * N + here] += 1
        R[k, j * N + ni] += 1
        R[k, i * N + nj] -= 1
        R[k, j * N + here] -= 1
        rows.append(R)
    curl = np.vstack(rows)
    one = np.ones(3 * N)
    x = np.stack(np.unravel_index(np.arange(N), (m, m, m)), 1).astype(float)
    return finish(dict(a=a, b=b, dir=d, gap=one, area=one, room=np.ones(N), curl=curl, grad=grad, seam=one, side=float(m), x=x))


def finish(box):
    """light's rates and waves, and the voltages of single counts"""
    box["N"] = N = len(box["room"])
    cap = box["area"] / box["gap"]
    box["cap"] = cap
    L = box["grad"].T @ (cap[:, None] * box["grad"])
    lam, v = np.linalg.eigh(L)
    assert lam[0] < 1e-9 < lam[1]
    box["volt"] = (v[:, 1:] / lam[1:]) @ v[:, 1:].T                                   # nought level taken out
    c = box["curl"] / np.sqrt(cap)
    w2, y = np.linalg.eigh(c.T @ (box["seam"][:, None] * c))
    still = len(cap) - (len(cap) - N - 2)                                             # lengthwise ones and the three even ones do not move
    assert w2[still - 1] < 1e-8 < w2[still]
    box["rate"] = np.sqrt(w2[still:])
    box["wave"] = y[:, still:] / np.sqrt(cap)[:, None]                                # walls x waves, sum of cap a^2 = 1
    box["jitter"] = (box["wave"] ** 2 / (2 * box["rate"])).sum(1)                     # <a^2> on each wall
    return box


def links(box, r, k=None):
    """for each wall what its voxel a gets from b, 4 x 4 (half, spin), and the tie's share that stays"""
    a, b = box["a"], box["b"]
    ph = 1.0 if k is None else np.exp(1j * box["gap"] * (box["dir"] @ np.asarray(k)))
    f = 1 / np.sqrt(box["room"][a] * box["room"][b]) * ph
    hop = np.einsum("l,li,ist->lst", -0.5j * f * box["area"], box["dir"], SIG)
    tie = -0.5 * r * box["cap"] * f
    J = np.einsum("hg,lst->lhsgt", TZ, hop) + np.einsum("hg,st,l->lhsgt", TX, np.eye(2), tie)
    return J.reshape(len(a), 4, 4)


def levels(box, r, k=None):
    N, a, b = box["N"], box["a"], box["b"]
    J = links(box, r, k)
    H = np.zeros((N, 4, N, 4), complex)
    np.add.at(H.transpose(0, 2, 1, 3), (a, b), J)
    np.add.at(H.transpose(0, 2, 1, 3), (b, a), J.conj().transpose(0, 2, 1))
    stay = np.zeros(N)
    np.add.at(stay, a, 0.5 * r * box["cap"] / box["room"][a])
    np.add.at(stay, b, 0.5 * r * box["cap"] / box["room"][b])
    i = np.arange(N)
    H.transpose(0, 2, 1, 3)[i, i] += stay[:, None, None] * np.kron(TX, np.eye(2))
    E, U = np.linalg.eigh(H.reshape(4 * N, 4 * N))
    return J, E, U


def even(box):
    """the four even waves, 4N x 4"""
    e = np.sqrt(box["room"] / box["room"].sum())
    return np.kron(e[:, None], np.eye(4))


def dressed(box, J, E, U, Q, slow, pattern=False):
    """The field's parts between the waves Q (4N x m). slow: how many of the lowest levels count as neither filled nor empty (4 for the even waves).
    Returns a dict of m x m matrices, energy E = 0, and 'slope', the moving part's derivative by E. pattern=True: also (all parts)|Q>, 4N x m."""
    N, a, b, m = box["N"], box["a"], box["b"], Q.shape[1]
    sg = np.sign(E)
    if slow:
        sg[np.argsort(abs(E))[:slow]] = 0
    q = Q.reshape(N, 4, m)
    out = {}
    S = ((U * sg) @ U.conj().T).reshape(N, 4, N, 4)
    st = 0.5 * np.einsum("ij,isjt,jtm->ism", box["volt"], S, q, optimize=True)
    li = np.zeros_like(st)
    np.add.at(li, a, -0.5 * box["jitter"][:, None, None] * np.einsum("lst,ltm->lsm", J, q[b]))
    np.add.at(li, b, -0.5 * box["jitter"][:, None, None] * np.einsum("lts,ltm->lsm", J.conj(), q[a]))
    # M_v |q> = sum over walls of a_v (i J |q_b> at a, -i J+ |q_a> at b); seen from the levels: U+ M |q>
    ya, yb = 1j * np.einsum("lst,ltm->lsm", J, q[b]), -1j * np.einsum("lts,ltm->lsm", J.conj(), q[a])
    u = U.reshape(N, 4, -1).conj()
    w, A = box["rate"], box["wave"]
    lev = abs(E)[:, None] + w[None]
    d0 = -np.where(E > 0, 1.0, -1.0)[:, None] / lev / (2 * w)                             # at E = 0
    d1 = -1 / lev ** 2 / (2 * w)
    O = []
    for j in range(m):
        R = np.einsum("lsn,ls->ln", u[a], ya[:, :, j]) + np.einsum("lsn,ls->ln", u[b], yb[:, :, j])     # walls x levels
        O.append(R.T @ A)                                                                                # levels x light's waves
    mv, sl = np.zeros((m, m), complex), np.zeros((m, m), complex)
    for i in range(m):
        for j in range(m):
            x = O[i].conj() * O[j]
            mv[i, j], sl[i, j] = (x * d0).sum(), (x * d1).sum()
    Qh = Q.conj().T
    out["steady"], out["link"], out["moving"], out["slope"] = Qh @ st.reshape(4 * N, m), Qh @ li.reshape(4 * N, m), mv, sl
    if pattern:
        back = np.zeros((N, 4, m), complex)
        for j in range(m):
            Z = U @ (O[j] * d0)                                                                          # 4N x light's waves
            Z = Z.reshape(N, 4, -1)
            za, zb = np.einsum("jsv,jv->js", Z[a], A), np.einsum("jsv,jv->js", Z[b], A)
            np.add.at(back[:, :, j], a, 1j * np.einsum("lst,lt->ls", J, zb))
            np.add.at(back[:, :, j], b, -1j * np.einsum("lts,lt->ls", J.conj(), za))
        out["steady on Q"], out["link on Q"], out["moving on Q"] = st.reshape(4 * N, m), li.reshape(4 * N, m), back.reshape(4 * N, m)
    return out


def parts(h):
    """a 4 x 4 matrix (half, spin) as numbers: along 1, the tie, tau y, half against half, and what is left"""
    c = {n: complex(np.trace(np.kron(t, np.eye(2)).conj().T @ h) / 4) for n, t in (("one", T0), ("weight", TX), ("y", TY), ("level", TZ))}
    left = h - sum(c[n] * np.kron(t, np.eye(2)) for n, t in (("one", T0), ("weight", TX), ("y", TY), ("level", TZ)))
    return {n: c[n].real for n in c}, float(max(abs(left).max(), max(abs(z.imag) for z in c.values())))


def push(box, r, k=0.1, steps=True):
    """push on weight and level, per e^2, each with its steady part; push on the step as 3 x 3 (spin, wave number), with its steady part"""
    J, E, U = levels(box, r)
    e = even(box)
    d = dressed(box, J, E, U, e, 4)
    allp, left = parts(d["steady"] + d["link"] + d["moving"])
    out = dict(weight=allp["weight"], level=allp["level"], one=allp["one"], y=allp["y"], left=left, weight_steady=parts(d["steady"])[0]["weight"], level_steady=parts(d["steady"])[0]["level"],
               zero=float(np.sort(abs(E))[:4].max()), next=float(np.sort(abs(E))[4]))
    if steps:
        t, ts = np.zeros((2, 3, 3)), np.zeros((2, 3, 3))
        for j in range(3):
            kk = np.zeros(3)
            kk[j] = k
            JJ, EE, UU = levels(box, r, kk)
            low = np.argsort(abs(EE))[:4]
            Q = UU[:, low] @ polar(UU[:, low].conj().T @ e)
            dd = dressed(box, JJ, EE, UU, Q, 0)
            H0 = Q.conj().T @ (UU[:, low] * EE[low]) @ (UU[:, low].conj().T @ Q)
            full = dd["steady"] + dd["link"] + dd["moving"] + 0.5 * (dd["slope"] @ H0 + H0 @ dd["slope"])
            for h, z in ((0, 1), (1, -1)):
                s = slice(2 * h, 2 * h + 2)
                for i in range(3):
                    t[h, i, j] = z * np.trace(SIG[i] @ full[s, s]).real / 2 / k
                    ts[h, i, j] = z * np.trace(SIG[i] @ dd["steady"][s, s]).real / 2 / k
        out["step"], out["step_steady"], out["halves_differ"] = t.mean(0), ts.mean(0), float(abs(t[0] - t[1]).max())
    return out


def polar(M):
    u, _, v = np.linalg.svd(M)
    return u @ v


if __name__ == "__main__":
    import time
    for m in (3, 4, 5, 6):
        t0 = time.time()
        x = push(cubes(m), 1.0)
        print(m, f"weight {E2*x['weight']:.6f} (steady {E2*x['weight_steady']:.6f}) level {E2*x['level']:.1e} one {E2*x['one']:.1e} y {E2*x['y']:.1e} left {x['left']:.0e} zero {x['zero']:.0e} next {x['next']:.3f}"
              f"  step {E2*x['step'][0,0]:.6f} {E2*x['step'][2,2]:.6f} off {abs(x['step']-np.diag(np.diag(x['step']))).max():.0e} halves {x['halves_differ']:.0e}  {time.time()-t0:.1f} s", flush=True)
