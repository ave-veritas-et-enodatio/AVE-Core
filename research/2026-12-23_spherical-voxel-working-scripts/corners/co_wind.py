"""Does the vacuum's flicker wind a corner up by itself? (question 157k, Q2454 on)

What an end that passes can do to half a unit, and looks the same with time run backward, is a turn: by any angle about any axis, four numbers whose squares add up to one.
Here every end of every seam has a turn of its own, nearly none at first, and all of them are soft: each gives way to its pull, by a few degrees a round.
At a third of a turn about the seams the four turns of a corner stand at right angles in the space of four, and that is the rule of section 9CX.

Usage: co_wind.py many net price draw [word ...]     very many kinds, one turn for each port, the same for whatever passes. net: foam1, foam2, ports2, or 1, 2, 3 for a foam without order
                 each       electrons and positrons with turns of their own at every port (Q2454, Q2456)
                 seams      turns about the seams themselves only, one angle for each end and sort
                 opposite   with each: start with electrons near a third one way round, positrons near a third the other way
                 own        the footprints' signs stay as they are and are not let settle on the best ring signs
                 new        all corners start at a third, left or right by lot; one corner by lot and all within two steps of it are new, with nearly no turn
                 seed       the other way about: one corner by lot and all within two steps of it start at a third, all others with nearly no turn
                 steps=1    with new or seed: all within one step of it, 0: that corner alone
                 hot        every port starts with any turn at all, by lot, and not with nearly none
                 third      all corners start at a third (nothing may move)
                 stiff=0.2  what a turn costs an end and kind: this many pairs times one less the cosine of half its angle, so half of it for a third of a turn
       co_wind.py one net price own draw [stiff=0.1] ...    one kind alone, worked in full; net: four, ports4; own -1: two different ends at one corner count a minus, 1: a plus
       co_wind.py curve net price degrees ...    very many kinds, every port held at the same twist about its seam: the level at each angle, for the picture
       co_wind.py lean degrees ...               one kind alone on the net ports4: two seams that join the same two corners lean towards each other at one end, and away from or towards each other at the other
A round: the crowd settles once, then every turn moves towards its pull. A level can only fall that way, but for the size of a step.
Unit: a pair. Energies for one corner and one kind. Step 0.75, two spins.
"""
import ctypes
import itertools
import sys

import numpy as np

from co_angle import NETS, Turning
from co_common import save
from co_settle import SIGMA, even, exclude
from co_loose import foam
from co_windings import box


def places(net):
    """For each end of each seam its corner and the number it has there; and its way as seen from the corner."""
    many, at, way = [0] * net.n, [], []
    for e, (a, b) in enumerate(net.seams):
        at.append(((a, many[a]), (b, many[b] + (a == b))))
        way.append((net.tips[e][0], -net.tips[e][1]))
        many[a] += 1
        many[b] += 1
    return np.array(at), np.array(way)


def nearly_none(rng, shape, most):
    """Turns by up to so many degrees about any axis, all by lot."""
    axis = rng.normal(size=(*shape, 3))
    axis /= np.linalg.norm(axis, axis=-1)[..., None]
    x = np.radians(rng.uniform(0, most, shape)) / 2
    return np.concatenate([np.cos(x)[..., None], np.sin(x)[..., None] * axis], -1)


def towards(W, pull, most):
    """Every turn moves towards its pull by at most so many degrees, as an angle in the space of four."""
    f = pull / np.maximum(np.linalg.norm(pull, axis=-1), 1e-300)[..., None]
    c = np.clip((W * f).sum(-1), -1, 1)
    side = f - c[..., None] * W
    long = np.linalg.norm(side, axis=-1)
    x = np.minimum(np.arccos(c), np.radians(most)) * (np.linalg.norm(pull, axis=-1) > 1e-12)
    return np.cos(x)[..., None] * W + np.sin(x)[..., None] * side / np.maximum(long, 1e-300)[..., None]


def right_angles(W, net, at):
    """For every corner the largest overlap of two of its turns (nought: at right angles), and its hand."""
    out, hand = [], []
    for c in range(net.n):
        w = np.array([W[e, k] for e in range(len(net.seams)) for k in (0, 1) if at[e, k, 0] == c])
        g = abs(w @ w.T - np.eye(len(w)))
        out.append(g.max())
        if len(w) == 4:
            order = np.argsort([at[e, k, 1] for e in range(len(net.seams)) for k in (0, 1) if at[e, k, 0] == c])
            hand.append(float(np.linalg.det(w[order])))
    return np.array(out), np.array(hand)


class Many:
    """Very many kinds: each feels the corners through their mean only, and the corners feel the sum of all kinds (as co_windings.Many, but with four crossings for each
    seam, since electrons and positrons may turn a corner each in their own way: an electron steps, a positron steps, a pair with the electron at the first corner, or at the second)."""

    def __init__(self, net, step, pair, price):
        self.net, n, m = net, net.n, len(net.seams)
        self.h, self.price = np.zeros((m, 4, 8, 8), complex), price
        for e in range(m):
            x, h = net.turn[e], self.h[e]
            h[0, 0:2, 2:4] = h[0, 2:4, 0:2] = -step[e] * np.eye(2)
            h[1, 4:6, 6:8] = h[1, 6:8, 4:6] = step[e] * np.eye(2)
            h[2, 0:2, 6:8], h[2, 6:8, 0:2] = pair[e] * x, pair[e] * x.conj().T
            h[3, 2:4, 4:6], h[3, 4:6, 2:4] = -pair[e] * x, -pair[e] * x.conj().T
        a, b = np.array(net.seams).T
        self.ends = np.stack([2 * a, 2 * a + 1, 2 * b, 2 * b + 1, 2 * n + 2 * a, 2 * n + 2 * a + 1, 2 * n + 2 * b, 2 * n + 2 * b + 1], 1)
        self.still = np.diag(np.r_[np.repeat(price, 2), -np.repeat(price, 2)]).astype(complex)
        self.a, self.b = a, b
        self.sort = np.array([(0, 0), (1, 1), (0, 1), (1, 0)])         # which sort of end moves at the seam's first corner and at its second, for the four crossings

    def kind(self, y):
        """Level of one kind for one corner if the crossings have strengths y, and what each brings at full strength."""
        H, k = self.still.copy(), self.ends
        np.add.at(H, (k[:, :, None], k[:, None, :]), np.einsum("eq,eqij->eij", y, self.h))
        w, v = np.linalg.eigh(H)
        sea = v[:, w < 0]
        rho = np.einsum("eik,ejk->eij", sea[k].conj(), sea[k])
        return (w[w < 0].sum() + 2 * np.sum(self.price)) / self.net.n, np.einsum("eqij,eij->eq", self.h, rho).real

    def corners(self, k, W):
        """The lowest state of what sits at the corners if the crossings pull with k: for each seam the table between its two corners."""
        n = self.net.n
        M = np.zeros((4 * n, 4 * n))
        i, j = 4 * self.b[:, None] + np.arange(4), 4 * self.a[:, None] + np.arange(4)
        m = np.einsum("eq,eqi,eqj->eij", k, W[:, 1][:, self.sort[:, 1]], W[:, 0][:, self.sort[:, 0]])
        np.add.at(M, (i[:, :, None], j[:, None, :]), m)
        np.add.at(M, (j[:, :, None], i[:, None, :]), -m.transpose(0, 2, 1))
        w, v = np.linalg.eigh(1j * M)
        C = (1j * (v * np.where(abs(w) < 1e-9, 0, np.sign(w))) @ v.conj().T).real
        return C[i[:, :, None], j[:, None, :]], w

    def strength(self, C, W):
        return np.einsum("eqi,eij,eqj->eq", W[:, 1][:, self.sort[:, 1]], C, W[:, 0][:, self.sort[:, 0]])

    def pulls(self, k, C, W):
        """For every turn (seam, end, sort) which way it is pulled."""
        F = np.zeros_like(W)
        for q, (s, t) in enumerate(self.sort):
            F[:, 0, s] -= k[:, q, None] * np.einsum("ei,eij->ej", W[:, 1, t], C)
            F[:, 1, t] -= k[:, q, None] * np.einsum("eij,ej->ei", C, W[:, 0, s])
        return F


def wind_many(net, price, best, draw, most=10., turn=3., rounds=1500, seams=False, own=False, each=False, opposite=False, new=None, stiff=0., hot=False):
    """From nearly no turn downhill. best: the best ring signs. new: these corners start with nearly no turn, all others at a third, left or right by lot."""
    rng, m = np.random.default_rng([157, 11, draw]), len(net.seams)
    st, pair, _ = even(net, .75)
    crowd, (at, way) = Many(net, st, pair, np.full(net.n, price)), places(net)
    if seams:                                           # turns about the seams themselves, an angle for each end and sort
        x = np.radians(rng.uniform(-most, most, (m, 2, 2)))
        x = x if each else np.repeat(x[:, :, :1], 2, 2)
        make = lambda x: np.concatenate([np.cos(x / 2)[..., None], np.sin(x / 2)[..., None] * way[:, :, None]], -1)
        W = make(x)
    else:
        W = nearly_none(rng, (m, 2, 2), most)
        if hot:                                         # any turn at all, by lot
            W = rng.normal(size=W.shape)
            W /= np.linalg.norm(W, axis=-1)[..., None]
        W = W if each else np.repeat(W[:, :, :1], 2, 2)
        if opposite:                                    # electrons a third one way round, positrons a third the other way, and a little off by lot
            third = np.concatenate([np.full((m, 2, 2, 1), .5), np.sqrt(.75) * way[:, :, None] * np.array([1, -1])[:, None]], -1)
            W = third + .1 * (W - np.array([1, 0, 0, 0]))
            W /= np.linalg.norm(W, axis=-1)[..., None]
        if new is not None:
            hand = rng.choice([1, -1], net.n)[at[:, :, 0]][:, :, None] * way
            old = ~np.isin(at[:, :, 0], new)
            W[old] = np.concatenate([np.full((m, 2, 1), .5), np.sqrt(.75) * hand], -1)[old][:, None]
    y = (rng.choice([1, -1], m) if own else best)[:, None] * rng.uniform(0, 1, m)[:, None] * np.ones(4)
    s = np.ones(m) if own else best * rng.choice([1, -1], m)
    seen, still, low, held = [], 0, (0., 0), own
    for k in range(rounds):
        E, pull = crowd.kind(y)
        cost = stiff / 2 * (1 - W[..., 0]).sum() / net.n                            # half of it for the electron's turn, half for the positron's
        E += cost
        C, w = crowd.corners(pull * s[:, None], W)
        x_ = crowd.strength(C, W)
        low = (E, k) if E < low[0] - 1e-6 else low
        held = held or (k > 260 and k > low[1] + 60)    # they keep hopping: from now on the signs stay as they are
        if not held:                                    # a footprint's sign gives way at once, so that the ring signs stay the best ones
            s = best * np.where(x_.sum(1) < 0, -1, 1)
        y = s[:, None] * x_
        if k < 200 and (k < 20 or abs(seen[-1] - E) > 1e-6):
            seen.append(E)
            settled = k
            continue
        seen.append(E)
        _, pull = crowd.kind(y)
        F = crowd.pulls(pull * s[:, None], C, W) + stiff / 2 * np.array([1, 0, 0, 0])
        F = F if each else np.repeat(F.sum(2, keepdims=True), 2, 2)
        if seams:
            slope = (F * np.concatenate([-np.sin(x / 2)[..., None], np.cos(x / 2)[..., None] * way[:, :, None]], -1)).sum(-1)
            size = np.abs((F * W).sum(-1)) + np.abs(slope) + 1e-300
            x = x + np.radians(turn) * np.clip(slope / size * 4, -1, 1)
            W = make(x)
        else:
            W = towards(W, F, turn)
        y = s[:, None] * crowd.strength(C, W)
        still = still + 1 if abs(seen[-1] - seen[-2]) < 1e-9 else 0
        if still > 20:
            break
    return dict(level=E, cost=float(cost), start=seen[settled], rounds=k + 1, up=float(np.max(np.diff(seen))), W=W, y=y, loose=float(np.sort(abs(w))[0]), hopped=bool(held and not own), x=x if seams else None, seen=seen)


PARTS = np.array([[np.eye(2)] + [-1j * way * s for s in SIGMA] for way in (1, -1)])          # what the four numbers of a turn stand for: at a corner with an even number of ends, odd


class One(Turning):
    """One kind in full, half a unit at each corner, every end of every seam with a turn of its own (the same for electrons and positrons)."""

    def seam(self, e, one, two, psi, out):
        """Adds seam e with these tables at its two corners, each for an even corner and an odd one, times psi."""
        a, b = self.net.seams[e]
        m = np.array([np.kron(one[i], two[j]) for i in (0, 1) for j in (0, 1)]).astype(self.kind)
        H, n, ptr = self.over[e], self.net.n, lambda x: x.ctypes.data_as(ctypes.c_void_p)
        which = (2 * (1 - self.at[a] % 2) + (1 - self.at[b] % 2)).astype(np.uint8)
        self.fast(*map(ctypes.c_int, psi.shape), *(ptr(x) for x in (H.indptr, H.indices, H.data, which, m)), ctypes.c_int(n - 1 - a), ctypes.c_int(n - 1 - b), ptr(psi), ptr(out))
        return out

    def times(self, psi, W):
        out = self.still * psi
        for e, (one, two) in enumerate(np.einsum("eki,wixy->ekwxy", W, PARTS)):
            self.seam(e, one, two, psi, out)
        return out

    def lowest(self, W, start, close=3e-4, most=10, many=2):
        """Davidson's way with two states at a time, from the ones before. Near no turn dozens of states lie together: then it goes on with the best one after so many steps."""
        rng, size = np.random.default_rng([157, 13]), len(self.states) << self.net.n
        shape, V = (len(self.states), 1 << self.net.n), None
        still = np.repeat(self.still.real, shape[1]).astype(np.float32)
        new = (rng.normal(size=(many, size)) + 1j * rng.normal(size=(many, size))).astype(self.kind) / (1 + still) if start is None else start
        for step in range(most + 1):
            new = new.copy()
            for _ in range(2 * (V is not None)):
                new = new - (new @ V.conj().T) @ V
            for i in range(many):
                for j in range(i):
                    new[i] -= np.vdot(new[j], new[i]) * new[j]
                new[i] /= np.linalg.norm(new[i])
            H_new = np.array([self.times(x.reshape(shape).copy(), W).ravel() for x in new])
            V, H = (new, H_new) if V is None else (np.vstack([V, new]), np.vstack([H, H_new]))
            G = V.conj() @ H.T
            w, u = np.linalg.eigh((G + G.conj().T) / 2)
            X, HX = ((u[:, :many].T @ A).astype(self.kind) for A in (V, H))
            rest = HX - w[:many, None].astype(np.float32) * X
            left = float(np.linalg.norm(rest[0]))
            if left < close:
                break
            if len(V) >= 16:
                V, H = X, HX
            far = still - np.float32(w[0])
            new = (rest / np.where(abs(far) < .1, .1, far)).astype(self.kind)
        return w[:many].astype(float), X, left

    def pulls(self, psi, W):
        """For every turn (seam, end) which way it is pulled."""
        T, F, none = np.einsum("eki,wixy->ekwxy", W, PARTS), np.zeros_like(W), np.zeros_like(psi)
        for e, i in itertools.product(range(len(W)), range(4)):
            F[e, 0, i] = -np.vdot(psi, self.seam(e, PARTS[:, i], T[e, 1], psi, none.copy())).real
            F[e, 1, i] = -np.vdot(psi, self.seam(e, T[e, 0], PARTS[:, i], psi, none.copy())).real
        return F


def wind_one(net, price, own, draw, most=10., turn=6., rounds=120, W=None, stiff=0.):
    step, pair, _ = even(net, .75)
    rng, (at, _), one = np.random.default_rng([157, 14, draw]), places(net), One(net, own, np.complex64)
    one.ready(np.ones(len(net.seams)), step, pair, np.full(net.n, price))
    W = nearly_none(rng, (len(net.seams), 2), most) if W is None else W
    X, seen = None, []
    for k in range(rounds):
        w, X, left = one.lowest(W, X, most=10 if k else 40)
        seen.append(float(w[0] + stiff * (1 - W[..., 0]).sum()) / net.n)            # stiff: what a full turn costs, twice over; a third costs half of it
        F = one.pulls(X[0].reshape(len(one.states), -1).copy(), W) + stiff * np.array([1, 0, 0, 0])
        off = right_angles(W, net, at)[0]
        lean = np.degrees(np.arccos(np.clip((W * F).sum(-1) / np.linalg.norm(F, axis=-1), -1, 1)))
        if left < 3e-4 and (lean.max() < .3 or (k > 5 and abs(seen[-1] - seen[-6]) < 1e-6)):
            break
        W = towards(W, F, turn)
    return dict(level=seen[-1], start=seen[0], up=float(max([0.] + list(np.diff(seen)))), rounds=k + 1, W=W, overlap=off, next=float(w[1] - w[0]), left=left, seen=seen)


def held(net, best, price, degrees):
    """Level of very many kinds with every port held at the same twist about its seam, from full strength everywhere and from strengths by lot: the lower of the two."""
    m, way = len(net.seams), places(net)[1]
    st, pair, _ = even(net, .75)
    crowd, x, low = Many(net, st, pair, np.full(net.n, price)), np.radians(degrees) / 2, []
    W = np.repeat(np.concatenate([np.full((m, 2, 1), np.cos(x)), np.sin(x) * way], -1)[:, :, None], 2, 2)
    for y in (np.ones(m), np.random.default_rng([157, 17]).uniform(0, 1, m)):
        y, s, seen = (best * y)[:, None] * np.ones(4), best.copy(), [0., 1.]
        while len(seen) < 150 and abs(seen[-1] - seen[-2]) > 1e-6:
            E, pull = crowd.kind(y)
            v = crowd.strength(crowd.corners(pull * s[:, None], W)[0], W)
            s = best * np.where(v.sum(1) < 0, -1, 1)
            y = s[:, None] * v
            seen.append(E)
        low.append(float(E))
    return low


def lean(degrees):
    """One kind alone on the net of four ports with four corners, all turns at right angles, but the two seams between the same two corners lean by so many degrees."""
    net = NETS["ports4"]()
    st, pair, _ = even(net, .75)
    (at, way), one, out = places(net), One(net, -1, np.complex64), {}
    one.ready(np.ones(len(net.seams)), st, pair, np.full(net.n, 3.))
    third, X = np.concatenate([np.full((len(net.seams), 2, 1), .5), np.sqrt(.75) * way], -1), None
    e, f = next((e, f) for e, f in itertools.combinations(range(len(net.seams)), 2) if tuple(net.seams[e]) == tuple(net.seams[f]))
    for deg in degrees:
        for far in (1, -1):
            W, x = third.copy(), np.radians(deg)
            for k, sign in ((0, 1), (1, far)):
                W[e, k], W[f, k] = np.cos(x) * third[e, k] + sign * np.sin(x) * third[f, k], np.cos(x) * third[f, k] + sign * np.sin(x) * third[e, k]
            for _ in range(3):
                w, X, left = one.lowest(W, X, close=1e-4, most=14 if X is not None else 40)
            out[f"{deg:g} {far}"] = float(w[0]) / net.n
            print(f"seams {e} and {f}, both from corner {net.seams[e][0]} to {net.seams[e][1]}, lean by {deg:g} degrees each, overlap {abs(np.sin(2 * x)):.2f}, at the far end "
                  f"{'the same way' if far > 0 else 'the other way'}: level {out[f'{deg:g} {far}']:.5f}, left {left:.0e}", flush=True)
    return out


def a_net(name):
    """A net, and the best ring signs for ends that exclude."""
    if name[-1].isdigit() and not name[0].isdigit():
        net, sign, like, cell = box(name[:-1], int(name[-1]))
        st, pair, _ = even(net, .75)
        starts = {k or "+": sign * np.array(v[0])[like] for k, v in cell.sorted(1).items()}
        return net, min(starts.values(), key=lambda s: exclude(net, s, st, pair, np.full(net.n, 3.))[0])
    net = foam(int(name))                               # a foam without order: all alike, as in question 157g
    return net, np.ones(len(net.seams))


def within_two(net, rng, steps=2):
    """One corner by lot and all within two steps of it (or as many as asked)."""
    got = {int(rng.integers(net.n))}
    for _ in range(steps):
        got |= {x for a, b in net.seams if a in got or b in got for x in (int(a), int(b))}
    return sorted(got)


if __name__ == "__main__":
    if sys.argv[1] == "lean":
        save("wind_lean.json", lean([float(x) for x in sys.argv[2:]]))
        sys.exit()
    if sys.argv[1] == "curve":
        some, net = {}, a_net(sys.argv[2])
        for x in sys.argv[4:]:
            some[x] = held(*net, float(sys.argv[3]), float(x))
            print(f"{sys.argv[2]}, price {sys.argv[3]}, every port at {x} degrees: from full strength {some[x][0]:.4f}, from strengths by lot {some[x][1]:.4f}", flush=True)
        save(f"wind_curve_{sys.argv[2]}_{sys.argv[3]}_{sys.argv[4]}.json", some)
        sys.exit()
    what, name, price, arg = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4:]
    stiff, word = float(([0] + [x[6:] for x in arg if x.startswith("stiff=")])[-1]), [x for x in arg if x.isalpha()]
    steps = int(([2] + [x[6:] for x in arg if x.startswith("steps=")])[-1])
    out = f"wind_{'_'.join(sys.argv[1:]).replace('=', '')}.json"
    if what == "many":
        net, best = a_net(name)
        draw, (at, way) = int(arg[0]), places(net)
        st, pair, _ = even(net, .75)
        exact = exclude(net, best, st, pair, np.full(net.n, price))[0]
        some = within_two(net, np.random.default_rng([157, 16, draw]), steps)
        new = [] if "third" in word else some if "new" in word else [int(c) for c in np.setdiff1d(np.arange(net.n), some)] if "seed" in word else None
        r = wind_many(net, price, best, draw, new=new, stiff=stiff, **{x: True for x in word if x in ("seams", "own", "each", "opposite", "hot")})
        W = r.pop("W")
        off = np.array([right_angles(W[:, :, k], net, at)[0] for k in (0, 1)]).max(0)
        apart = 1 - abs((W[:, :, 0] * W[:, :, 1]).sum(-1))
        angle = np.degrees(2 * np.arccos(np.clip(abs(W[..., 0]), 0, 1)))
        r.update(net=name, corners=net.n, exact=float(exact), overlap=off.tolist(), square=float((off < .05).mean()), apart=float(apart.max()), new=new, turn=angle[:, :, 0].round(2).tolist())
        text = ""
        if "seams" in word:
            r["hand"] = [float(np.mean([np.sign(W[e, k, 0, 0] * W[e, k, 0, 1:] @ way[e, k]) for e in range(len(W)) for k in (0, 1) if at[e, k, 0] == c])) for c in range(net.n)]
            r["off_a_third"], r["angle"] = float(abs(angle - 120).max()), np.degrees(r["x"]).tolist()
            text = f", farthest from a third {r['off_a_third']:.2f} degrees, corners all of one hand {np.mean(np.abs(r['hand']) > .99):.3f}, left ones among them {np.mean(np.array(r['hand']) > .99):.2f}"
        if new:
            rest = np.setdiff1d(np.arange(net.n), new)
            text = f", {len(new)} new corners: largest overlap {off[new].max():.3f}, of the others {off[rest].max():.3f}"
            faces = {True: [], False: []}                                                       # the new corners' ports, by whether they face another new corner or an old one: turn and strength of the seam
            for e, k in np.argwhere(np.isin(at[:, :, 0], new)):
                faces[bool(at[e, 1 - k, 0] in new)].append((float(angle[e, k, 0]), float(abs(r["y"][e].mean()))))
            r["face_new"], r["face_old"] = faces[True], faces[False]
            for word_, x in (("an old", faces[False]), ("a new", faces[True])):
                if x:
                    text += f"; {len(x)} ports that face {word_} corner, {sum(b < .1 for _, b in x)} of them on a dead seam, the others turned by {min([a for a, b in x if b >= .1], default=0):.0f} to {max([a for a, b in x if b >= .1], default=0):.0f} degrees"
        r.pop("x")
        r["sign_apart"] = float((np.sign(r["y"]) != np.sign(r["y"][:, :1])).any(1).mean())         # seams at which the four crossings don't all have the same sign
        r["y"] = r["y"].tolist()
        print(f"{name}, price {price:g}, {' '.join(arg)}: {net.n} corners, from {r['start']:.4f} to {r['level']:.4f} (of it stiffness {r['cost']:.4f}) in {r['rounds']} rounds, exact rule {exact:.4f}, never up by more than "
              f"{r['up']:.1e}; corners at right angles {r['square']:.3f}, mean overlap {off.mean():.3f}, electron and positron apart at most {r['apart']:.1e}{', signs held at the end' if r['hopped'] else ''}{text}", flush=True)
    else:                                               # one kind alone
        net, own, draw = NETS[name](), int(arg[0]), int(arg[1])
        st, pair, _ = even(net, .75)
        exact = sorted({round(float(exclude(net, s, st, pair, np.full(net.n, price))[0]), 5) for s in net.choices()})
        r = wind_one(net, price, own, draw, stiff=stiff)
        r.update(net=name, exact=exact, W=r["W"].tolist(), overlap=r["overlap"].tolist())
        print(f"{name}, price {price:g}, {' '.join(arg)}: from {r['start']:.4f} to {r['level']:.4f} in {r['rounds']} rounds (exact rule {exact[:4]}), never up by more than {r['up']:.1e}; largest overlap of two "
              f"turns at each corner {[round(x, 3) for x in r['overlap']]}, next level {r['next']:.3f}, left {r['left']:.0e}", flush=True)
    save(out, r)
