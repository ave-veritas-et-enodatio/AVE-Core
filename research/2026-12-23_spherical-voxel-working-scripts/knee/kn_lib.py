"""Charge pushed onto one voxel or a patch of an endless net that is made of loads only, every other voxel neutral. For the kn_ scripts (lines Q2537 to Q2552).

Written anew, without ../traffic/. A net has one or two voxels in a cell and four numbers on each voxel for every wave. Units: hops and port lengths on the four-port
net, beats (hbar c / s) and s on Kelvin's foam.

FourPorts(tied, ports, wound, store)   the net and the row of section 9DL: store Z + 2 wound sin(t) Y on a voxel, -(1 + 2 ports cos t)(Z - i tied X e.sigma) through a port
Kelvin(tie, a, b)                      Kelvin's foam and the loads of section 9DU: hop by area, tie by area, a row with two steps a and b

What is new against section 9TC is the far part. The charge that the loads give off is split in two:
    q[V] = chi V + bent[V].
chi, the small-signal answer, is known at every wave number, so its inverse, the net's own Coulomb law D, holds for the endless net. What is bent sits close to the
push and is worked exactly on a cluster of voxels: V = D (Q - bent[V]). No voltage is cut off or set by hand outside the cluster.

Everything is for one wave of charge one, or for one share of the known mix MIX = one wave of charge 1, three of 2/3, three of 1/3."""
import itertools
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np                                                                                             # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
MIX = ((1, 1.), (3, 2 / 3), (3, 1 / 3))
SQUARES = sum(m * q * q for m, q in MIX)                                                                       # 8/3
ONE, X, Y, Z = np.eye(2), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.]).astype(complex)
SIGMA = np.array([X, Y, Z])


def say(out, *t):
    line = " ".join(str(x) for x in t); out.append(line); print(line, flush=True)


def keep(out, name):
    with open(os.path.join(OUT, name), "w") as f: f.write("\n".join(out) + "\n")


class Net:
    """cell (rows are its edges), tau (places of its voxels), and the levels' matrix H(k, t) in the gauge where a hop from r to r' has the phase k.(r' - r)"""

    def spots(s, n, off=.5):
        x = (np.arange(n) + off) / n
        return np.stack(np.meshgrid(x, x, x, indexing="ij"), -1).reshape(-1, 3)

    def wave_numbers(s, n, off=.5): return s.spots(n, off) @ (2 * np.pi * np.linalg.inv(s.cell).T)

    def near(s, most, center=None, far=6):
        """voxels in order of their distance from `center` (a voxel at the origin if None): cells, kinds, distances; whole shells only"""
        c = np.array(list(itertools.product(range(-far, far + 1), repeat=3))); center = s.tau[0] if center is None else center
        C = np.concatenate([c] * len(s.tau)); K = np.repeat(np.arange(len(s.tau)), len(c)); r = np.round(np.linalg.norm(C @ s.cell + s.tau[K] - center, axis=1), 6)
        o = np.lexsort((C[:, 2], C[:, 1], C[:, 0], K, r)); r = r[o]
        while most < len(r) and r[most] == r[most - 1]: most += 1
        return C[o][:most], K[o][:most], r[:most]

    def place(s, C, K): return C @ s.cell + s.tau[K]


class FourPorts(Net):
    name = "four ports"

    def __init__(s, tied=1.39, ports=.1, wound=.5, store=4.):
        s.e = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / 3 ** .5
        s.cell = s.e[0] - s.e[1:]; s.tau = np.array([np.zeros(3), s.e[0]]); s.tied, s.ports, s.wound, s.store = tied, ports, wound, store
        s.room = abs(np.linalg.det(s.cell)) / 2; s.first = np.pi                                               # the wave of the row whose level crosses first (section 9TC)
        s.step = np.array([-(np.kron(Z, ONE) - 1j * tied * np.kron(X, np.tensordot(v, SIGMA, 1))) for v in s.e])

    def row(s, m): return [(2 * np.pi * (i + .5) / m, 2 / m) for i in range(m // 2)]                            # t and a full turn less t give the same

    def H(s, k, t):
        """t None: one light wave, store four and steps of one"""
        big = 1. if t is None else 1 + 2 * s.ports * np.cos(t)
        own = 4 * np.kron(Z, ONE) if t is None else s.store * np.kron(Z, ONE) + 2 * s.wound * np.sin(t) * np.kron(Y, ONE)
        up = big * np.einsum("kb,bij->kij", np.exp(1j * k @ s.e.T), s.step); H = np.zeros((len(k), 8, 8), complex)
        H[:, :4, :4] = H[:, 4:, 4:] = own; H[:, :4, 4:] = up; H[:, 4:, :4] = up.conj().swapaxes(1, 2)
        return H

    def laplace(s, q):
        f = np.exp(1j * q @ s.e.T).sum(1); L = np.zeros((len(q), 2, 2), complex)
        L[:, 0, 0] = L[:, 1, 1] = 4; L[:, 0, 1] = -f; L[:, 1, 0] = -f.conj()
        return L


class Kelvin(Net):
    name = "Kelvin's foam"

    def __init__(s, tie=.812, a=.6327, b=.2582):
        c = 2 ** (1 / 3); s.cell = c / 2 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1.]]); s.tau = np.zeros((1, 3)); s.room = 1.; s.tie, s.a, s.b = tie, a, b
        edge = (1 / (8 * 2 ** .5)) ** (1 / 3); six, four = 3 * 3 ** .5 / 2 * edge ** 2, edge ** 2              # side and walls of the 14-sided voxel of unit room
        s.R = np.array([[1, 1, 1], [1, 1, -1], [1, -1, 1], [-1, 1, 1], [2, 0, 0], [0, 2, 0], [0, 0, 2.]]) * c / 2
        s.A = np.array([six] * 4 + [four] * 3); s.l = np.linalg.norm(s.R, axis=1); s.u = s.R / s.l[:, None]; s.first = 0.

    def row(s, m): return [(np.pi * (i + .5) / m, 1 / m) for i in range(m)]

    def H(s, k, t):
        """t None: one light wave"""
        p = k @ s.R.T; S = np.sin(p) * s.A @ s.u; W = (1 - np.cos(p)) @ (s.tie * s.A); m = 0.
        if t is not None: W = W - (s.a + s.b) * np.cos(t); m = (s.a - s.b) * np.sin(t)
        M = np.einsum("ka,aij->kij", S, SIGMA) + 1j * W[:, None, None] * ONE; H = np.zeros((len(k), 4, 4), complex)
        H[:, :2, 2:] = M; H[:, 2:, :2] = M.conj().swapaxes(1, 2); H[:, range(2), range(2)] = m; H[:, range(2, 4), range(2, 4)] = -m
        return H

    def laplace(s, q): return ((2 - 2 * np.cos(q @ s.R.T)) @ (s.A / s.l))[:, None, None].astype(complex)


# ---------------------------------------------------------------------------------------------------------------- the net's own Coulomb law
def small_signal(net, q, waves, nk):
    """what charge a small voltage of wave number q moves on each kind of voxel: matrix (kinds, kinds), for one wave"""
    k = net.wave_numbers(nk); z = len(net.tau); P = np.zeros((z, z), complex)
    for t, w in waves:
        (e0, V0), (e1, V1) = np.linalg.eigh(net.H(k - q / 2, t)), np.linalg.eigh(net.H(k + q / 2, t)); h = 2 * z
        v0, c0, v1, c1 = V0[:, :, :h], V0[:, :, h:], V1[:, :, :h], V1[:, :, h:]
        up = np.array([v0[:, 4 * a:4 * a + 4].conj().swapaxes(1, 2) @ c1[:, 4 * a:4 * a + 4] for a in range(z)])   # <v,k| a |c,k+q>
        dn = np.array([c0[:, 4 * a:4 * a + 4].conj().swapaxes(1, 2) @ v1[:, 4 * a:4 * a + 4] for a in range(z)])   # <c,k| a |v,k+q>
        P += w / len(k) * (np.einsum("akvc,bkvc,kvc->ab", up, up.conj(), 1 / (e1[:, None, h:] - e0[:, :h, None]), optimize=True)
                           + np.einsum("akcv,bkcv,kcv->ab", dn, dn.conj(), 1 / (e0[:, h:, None] - e1[:, None, :h]), optimize=True))
    return P


def _soft(job):
    net, q, waves, nk = job
    return small_signal(net, q, waves, nk)


class Coulomb:
    """D(r, r'): voltage at r for one unit of charge held at r', every other voxel neutral. A plain net of capacitors with the right long waves, plus a rest that dies out fast."""

    def __init__(s, net, waves, nq=8, nk=8, pool=None):
        s.net = net; z = len(net.tau); do = pool.map if pool else map
        u = np.array([[1, 0, 0], [1, 1, 0], [1, 1, 1], [.3, .5, .8]]); u = u / np.linalg.norm(u, axis=1)[:, None]; one = np.ones(z)
        jobs = [(net, x * v, waves, nk + 2) for v in u for x in (.05, .1)]; P = np.array(list(do(_soft, jobs)))
        eps = np.array([(z ** 2 / (one @ np.linalg.inv(p) @ one)).real / (x * x) for p, (_, _, _, _), x in zip(P, jobs, [.05, .1] * 4)]).reshape(4, 2)
        s.eps = (4 * eps[:, 0] - eps[:, 1]) / 3                                                                # charge in a cell for voltage and wave number squared
        lap = np.array([(z ** 2 / (one @ np.linalg.inv(net.laplace(np.array([x * v]))[0]) @ one)).real / (x * x) for v in u for x in (.05, .1)]).reshape(4, 2)
        s.c = float(np.mean(s.eps) / np.mean((4 * lap[:, 0] - lap[:, 1]) / 3)); s.bulk = float(np.mean(s.eps)) / (z * net.room)     # epsilon in units of the net
        s.q = net.wave_numbers(nq); half = [i for i in range(len(s.q)) if tuple(net.spots(nq)[i]) < tuple(1 - net.spots(nq)[i])]
        got = list(do(_soft, [(net, s.q[i], waves, nk) for i in half])); s.P = np.array(got); s.half = s.q[half]
        s.rest = np.linalg.inv(s.P) - np.linalg.inv(net.laplace(s.half)) / s.c
        x, w = np.polynomial.legendre.leggauss(56); y, wy = x ** 3 / 2, w * 3 * x ** 2 / 2                       # crowds round wave number nought
        G = np.stack(np.meshgrid(y, y, y, indexing="ij"), -1).reshape(-1, 3); ww = np.einsum("i,j,k->ijk", wy, wy, wy).ravel(); up = G[:, 0] > 0
        s.fq, s.fw = G[up] @ (2 * np.pi * np.linalg.inv(net.cell).T), 2 * ww[up]; s.fL = np.linalg.inv(net.laplace(s.fq)) / s.c; s.seen = {}

    def __call__(s, r, a, b, far=9.):
        """r: from the charge (kind b) to the voxel (kind a), arrays"""
        r = np.atleast_2d(r); a = np.broadcast_to(a, len(r)); b = np.broadcast_to(b, len(r)); out = np.empty(len(r)); d = np.linalg.norm(r, axis=1)
        for i in range(len(r)):
            if d[i] > far: out[i] = 1 / (4 * np.pi * s.bulk * d[i]); continue
            key = (int(a[i]), int(b[i])) + tuple(np.sort(np.round(np.abs(r[i]), 5))) + (float(np.round(np.prod(r[i]), 4)),)
            if key not in s.seen:
                s.seen[key] = float(s.fw @ (np.exp(1j * s.fq @ r[i]) * s.fL[:, a[i], b[i]]).real + 2 * (np.exp(1j * s.half @ r[i]) * s.rest[:, a[i], b[i]]).real.sum() / len(s.q))
            out[i] = s.seen[key]
        return out

    def table(s, p, kp, r, kr):
        """matrix D between places p (rows) and r"""
        i, j = np.indices((len(p), len(r))).reshape(2, -1)
        return s(p[i] - r[j], kp[i], kr[j]).reshape(len(p), len(r))


# ---------------------------------------------------------------------------------------------------------------- symmetry: twelve turns about a voxel
def turns():
    """the twelve turns that keep a four-port voxel (and Kelvin's), with their action on spin and the index of their threefold part"""
    out = []; flips = [np.diag(v).astype(float) for v in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]; cyc = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0.]])
    spin = [ONE.astype(complex), 1j * X, 1j * Y, 1j * Z]; c = (ONE - 1j * (X + Y + Z)) / 2                       # a third of a turn about (1,1,1)
    for n in range(3):
        for f, u in zip(flips, spin): out.append((f @ np.linalg.matrix_power(cyc, n), u @ np.linalg.matrix_power(c, n), n))
    for R, U, n in out: assert all(np.allclose(U @ SIGMA[a] @ U.conj().T, np.einsum("b,bij->ij", R[:, a], SIGMA)) for a in range(3))
    return out


class Sorted:
    """a cluster round a voxel cut into orbits under the twelve turns, and a basis in which every answer falls into three blocks, each met twice"""

    def __init__(s, net, C, K):
        s.net, s.C, s.K, s.r = net, C, K, net.place(C, K); m = len(C); T = turns(); where = {tuple(np.round(p, 4) + 0.): i for i, p in enumerate(s.r)}
        s.image = np.array([[where[tuple(np.round(R @ p, 4) + 0.)] for p in s.r] for R, _, _ in T]); label = -np.ones(m, int); s.orbits = []
        for i in range(m):
            if label[i] < 0: o = np.unique(s.image[:, i]); label[o] = len(s.orbits); s.orbits.append(o)
        s.label, s.count = label, np.array([len(o) for o in s.orbits]); s.rep = np.array([o[0] for o in s.orbits]); s.dist = np.linalg.norm(s.r[s.rep], axis=1); w = np.exp(2j * np.pi / 3); s.basis = []
        for kind in range(3):                                                    # the three two-fold sorts of a spin one-half under the turns
            cols, tag = [], []
            for j, o in enumerate(s.orbits):
                at = {x: a for a, x in enumerate(o)}; P = np.zeros((4 * len(o), 4 * len(o)), complex)
                for (R, U, n), im in zip(T, s.image):
                    d = np.conj(U[0, 0] * w ** (kind * n)) * 2 / 12                # plus and minus a full turn give the same
                    for a, x in enumerate(o): b = at[im[x]]; P[4 * b:4 * b + 4, 4 * a:4 * a + 4] += d * np.kron(ONE, U)
                e, v = np.linalg.eigh((P + P.conj().T) / 2); assert abs(P - P.conj().T).max() < 1e-9 and (np.minimum(abs(e), abs(e - 1)) < 1e-9).all()
                v = v[:, e > .5]; c = np.zeros((4 * m, v.shape[1]), complex); c[(4 * o[:, None] + np.arange(4)).ravel()] = v; cols.append(c); tag += [j] * v.shape[1]
            s.basis.append((np.concatenate(cols, 1), np.array(tag)))
        assert 2 * sum(b.shape[1] for b, _ in s.basis) == 4 * m

    def cut(s, G): return [b.conj().T @ (G @ b) for b, _ in s.basis]


# ---------------------------------------------------------------------------------------------------------------- what is bent, on a cluster
def reach(net, t, z, C, K, n, sort=None):
    """the undisturbed answer (z - H)^-1 between all voxels of a cluster, for each z: (z, 4m, 4m); with `sort` its three blocks"""
    k = net.wave_numbers(n); H = net.H(k, t); kinds = len(net.tau); m = len(C); f = np.exp(1j * k @ (net.tau[:, None] - net.tau[None]).reshape(-1, 3).T).reshape(-1, kinds, kinds)
    d = (C[:, None] - C[None]).reshape(-1, 3); R, back = np.unique(d, axis=0, return_inverse=True); back = back.reshape(m, m)
    turn = np.exp(1j * np.pi * R.sum(1) / n); out = []; one = np.eye(4 * kinds)
    for x in z:
        G = np.linalg.inv(x * one - H).reshape(-1, kinds, 4, kinds, 4) * f[:, :, None, :, None]
        G = np.fft.ifftn(G.reshape(n, n, n, kinds, 4, kinds, 4), axes=(0, 1, 2))[R[:, 0] % n, R[:, 1] % n, R[:, 2] % n] * turn[:, None, None, None, None]
        G = G[back, K[:, None], :, K[None, :], :].transpose(0, 2, 1, 3).reshape(4 * m, 4 * m); out.append(G if sort is None else sort.cut(G))
    return np.array(out) if sort is None else [np.array([o[i] for o in out]) for i in range(3)]


def beats(low=-9., high=12., step=.6):
    u = np.arange(low, high + step / 2, step)
    return np.exp(u), np.exp(u) * step / np.pi


def _part(job):
    net, t, w, C, K, n, sort = job; o, u = beats()
    return reach(net, t, 1j * o, C, K, n, sort), u * w


class Cluster:
    """the loads' answer to any voltages on a cluster round one voxel, alike on each orbit, all others at nought; and with it the voltages for any charges held there with
    every other voxel of the endless net neutral"""

    def __init__(s, net, coulomb, most, m=8, n=12, mix=MIX, pool=None):
        s.net, s.D, s.mix = net, coulomb, mix; s.C, s.K, _ = net.near(most); s.sort = Sorted(net, s.C, s.K); s.r = s.sort.r; s.count = s.sort.count; s.N = len(s.count); do = pool.map if pool else map
        s.parts = list(do(_part, [(net, t, w, s.C, s.K, n, s.sort) for t, w in net.row(m)])); s.squares = sum(a * b * b for a, b in mix)
        s.Dcc = s.table(s.r[s.sort.rep], s.K[s.sort.rep]); s.chi = s.charge(np.zeros(s.N))[1]

    def table(s, places, kinds):
        """voltage at these places for one unit of charge on EACH voxel of an orbit"""
        d = s.D.table(places, kinds, s.r, s.K) / s.squares
        return np.stack([d[:, o].sum(1) for o in s.sort.orbits], 1)

    def one(s, V):
        """charge given off by each voxel of an orbit and its change with each orbit's voltage, for one wave of charge one"""
        q, Y = np.zeros(s.N), np.zeros((s.N, s.N))
        for blocks, w in s.parts:
            for G, (_, tag) in zip(blocks, s.sort.basis):
                X = np.linalg.solve(np.eye(len(tag)) - G * V[tag][None, None, :], G); q -= 2 * np.bincount(tag, np.einsum("n,nii->i", w, X).real, s.N)
                y = -2 * np.einsum("n,nij->ij", w, (X * X.swapaxes(1, 2)).real); B = np.eye(s.N)[tag]; Y += B.T @ y @ B
        return q / s.count, Y / s.count[:, None]

    def charge(s, V):
        q, J = 0., 0.
        for a, b in s.mix: x, y = s.one(b * V); q, J = q + a * b * x, J + a * b * b * y
        return q, J

    def energy(s, Q, V, bent):
        """what is stored when the charges Q are held, every other voxel neutral, per share of the mix: worked from the filled levels, not from the push"""
        cost = 0.
        for a, b in s.mix:
            for blocks, w in s.parts:
                for G, (_, tag) in zip(blocks, s.sort.basis): cost -= 2 * a * w @ np.linalg.slogdet(np.eye(len(tag)) - G * (b * V[tag])[None, None, :])[1]
        n = s.count
        return .5 * (n * Q) @ V + .5 * (n * V) @ bent + cost + .5 * (n * V) @ (s.chi @ V)

    def solve(s, Q, V=None, tol=1e-9, it=40):
        """voltages of the orbits for the charges Q held on each of their voxels (per share of the mix), every other voxel neutral; returns them and what is bent"""
        V = s.Dcc @ Q if V is None else V.copy()
        for turn in range(it):
            q, J = s.charge(V); bent = q - s.chi @ V; F = V - s.Dcc @ (Q - bent); e = abs(F).max()
            if e < tol: return V, bent, turn
            d = np.linalg.solve(np.eye(s.N) + s.Dcc @ (J - s.chi), F); V = V - d * min(1., .8 / max(abs(d).max(), 1e-12))
        raise RuntimeError("no rest: %.1e" % e)


class Edge:
    """the answer at rest on a wide set of voxels, to see when the first level of a wave comes to nought"""

    def __init__(s, cl, wide, ts, n=14):
        net = cl.net; s.cl = cl; s.C, s.K, _ = net.near(wide); assert (s.C[:len(cl.C)] == cl.C).all() and (s.K[:len(cl.C)] == cl.K).all(); s.sort = Sorted(net, s.C, s.K); s.ts = ts
        assert all((a == b).all() for a, b in zip(s.sort.orbits, cl.sort.orbits)); s.G = [reach(net, t, [0.], s.C, s.K, n, s.sort) for t in ts]
        rep = s.sort.rep[cl.N:]; s.far = cl.table(s.sort.r[rep], s.K[rep]) if len(rep) else np.zeros((0, cl.N))

    def volts(s, V, Q, bent): return np.append(V, s.far @ (Q - bent))

    def near(s, full, charge=1.):
        """largest value of voltage times answer at rest, for each wave asked for: at 1 its first level is at nought. No voltage may lie below nought"""
        assert full.min() > -1e-9; out = []
        for blocks in s.G:
            e = []
            for g, (_, tag) in zip(blocks, s.sort.basis): r = np.sqrt(np.maximum(charge * full[tag], 0)); e.append(np.linalg.eigvalsh(r[:, None] * g[0] * r[None])[-1])
            out.append(float(max(e)))
        return out


def first_pair(cl, edge, patch, start, charge=1., tol=1e-4, V=None, tell=None):
    """the push (per share of the mix, in all) at which the first level comes to nought. patch: how a push of one is shared out, charge on each voxel of an orbit"""
    Q, seen, good = start, [], None
    for _ in range(40):
        try: V, bent, turns = cl.solve(Q * patch, None if good is None else good * Q / seen[-1][0])
        except RuntimeError: Q = .8 * Q if good is None else (Q + seen[-1][0]) / 2; continue                    # past the first pair the charge jumps: step back
        good = V; full = edge.volts(V, Q * patch, bent); near = edge.near(full, charge); seen.append((Q, max(near)))
        if tell: tell("   push %.5f  voltage %.4f  near %s  turns %d" % (Q, V[0], np.round(near, 5), turns))
        if abs(max(near) - 1) < tol: return Q, full, near, V, bent
        if len(seen) == 1: new = Q * (1 + .7 * (1 / max(near) - 1))
        else: (a, x), (b, y) = seen[-2:]; new = b + (1 - y) * (b - a) / (y - x) if abs(y - x) > 1e-12 else b * 1.01
        Q = float(np.clip(new, .75 * Q, 1.2 * Q))
    raise RuntimeError("no first pair: %s" % seen[-3:])
