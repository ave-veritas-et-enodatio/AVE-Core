"""How exact does a corner's click have to be? (question 157g, Q2419 to Q2427)

Usage: co_loose.py kept whole|four more price class many angle ...    follows the many lowest states from the first angle on, with so many electrons more than positrons,
                                                                 and says how much of them is kept from angle to angle and how far the next level is. With two more
                                                                 it also lets two electrons, both up, trade places round every wall of three corners. The first
                                                                 angle named once more: go back to it and start from there (Q2419 to Q2423, Q2426, Q2427).
                                                                 The word plus or room at the end: two unlike ends at one corner count a plus, or a corner has room
                                                                 for one end only (question 157h). tight: levels to a thousandth. drawn: the seams' strengths by lot
       co_loose.py crooked whole|four more price class many draws tilt [plus|room]     every click at every corner off by itself, by an angle and a tilt drawn by lot
                                                                 (Q2433, Q2434): the lowest states, the next level, and two that trade
       co_loose.py alike price ...                               at a third of a turn on the smallest whole foam, worked without parts: how many states lie equally low
       co_loose.py many 1|2|3 angle ...                          very many kinds on a foam without order: the level over the angle, and the lowest level of the
                                                                 corners' windings against the least that is possible by hand (Q2424, Q2425)
A trade: one electron at corner 2 goes to 3, the one at 1 to 2, the one at 3 to 1, each step a crossing at full strength with its turns of the corners. Beside
it one electron alone goes round, 1 to 2 to 3 to 1, over the same seams. Both are read off the same states: the first where 1 and 2 hold one electron each,
up, and nothing else and 3 is empty, the second where 1 holds one and 2 and 3 are empty. Ends that share count both alike, ends that exclude count a minus
between them, both in full. States that lie equally low may count a ring with opposite signs, so both are tables over these states, and the trade is laid
beside the lone trip state by state: trace of (lone trip)^+ (trade). It does not depend on how the states are mixed.
Unit: a pair. Step 0.75. One kind of particle and its opposite, two spins, a minus for two different ends at one corner.
"""
import collections
import itertools
import sys

import numpy as np

from co_angle import NETS, Turning, classes, even
from co_common import net as straight, save
from co_settle import FOUR, SIGMA, Net
from co_windings import Many, overlap

HOLD = .003                                             # levels of the whole piece that lie closer than this are taken as one


def dots(a, b, piece=1 << 17):
    """All products of the rows of a with those of b, bit by bit so that little is held at a time."""
    return sum((a[:, k:k + piece].conj() @ b[:, k:k + piece].T).astype(complex) for k in range(0, a.shape[1], piece))


def mix(u, a, piece=1 << 17):
    """Mixtures of the rows of a, one for each row of u."""
    out = np.empty((len(u), a.shape[1]), a.dtype)
    for k in range(0, a.shape[1], piece):
        out[:, k:k + piece] = u.astype(a.dtype) @ a[:, k:k + piece]
    return out


def mix_here(u, a, held, piece=1 << 17):
    """The same, put in the place of the first rows of a."""
    for k in range(0, a.shape[1], piece):
        a[:len(u), k:k + piece] = u.astype(a.dtype) @ a[:held, k:k + piece]


class Kept:
    def __init__(self, net, more, price, s, step=.75, own=-1, draw=None):
        self.net, self.s = net, s
        step, pair, _ = even(net, step)
        if draw is not None:
            rng = np.random.default_rng([157, draw])
            step, pair = step * rng.uniform(.7, 1.3, len(step)), rng.uniform(.7, 1.3, len(step))
        self.table = Turning(net, own, more=more)
        self.table.ready(s, step, pair, np.full(net.n, price))
        self.size = (len(self.table.states), 1 << net.n)
        self.pick = {}

    def crooked(self, draw, tilt):
        """Every click at every corner off by itself: an angle between 90 and 150 degrees, about an axis up to tilt degrees off its seam, all drawn by lot."""
        rng = np.random.default_rng([157, 8, draw])
        tips = []
        for pair in self.net.tips:
            two = []
            for tip in pair:
                tip = np.array(tip, float)
                side = np.cross(tip, rng.normal(size=3))
                x = np.radians(rng.uniform(0, tilt))
                two.append(np.cos(x) * tip + np.sin(x) * side / np.linalg.norm(side))
            tips.append(tuple(two))
        self.net.tips = tips
        return rng.uniform(90, 150, (len(tips), 2))

    def lowest(self, degrees, start, many, spare=3, close=.02, most=150):
        """The many lowest levels of the whole piece and their states, copies of equal levels too: Davidson's way with a whole block of states at a time.
        start: states from before; something drawn by lot is always mixed in, so nothing is left out."""
        angle, rng = np.radians(degrees if np.ndim(degrees) else np.full(self.net.n, degrees)), np.random.default_rng([157, 7])
        size, block, still = self.size[0] * self.size[1], many + spare, np.repeat(self.table.still.real, self.size[1])
        V, H = (np.empty((4 * block, size), np.complex64) for _ in range(2))
        new = np.empty((block, size), np.complex64)
        for k in range(block):
            new[k] = (rng.normal(size=size).astype(np.float32) + 1j * rng.normal(size=size).astype(np.float32)) / (1 + still) / np.sqrt(size)
            if start is not None and k < len(start):
                new[k] = start[k] + (.1 if k < many else .5) * new[k]
        held, G = 0, np.zeros((4 * block,) * 2, complex)
        for turn in range(most):
            count = block
            for _ in range(2):                          # at right angles to all before and to each other
                if held:
                    new[:count] -= mix(dots(V[:held], new[:count]).T, V[:held])
                w, u = np.linalg.eigh(dots(new[:count], new[:count]))
                good = w > 1e-9 * w[-1]
                mix_here((u[:, good] / np.sqrt(w[good])).T, new, count)
                count = int(good.sum())
            V[held:held + count] = new[:count]
            for k in range(count):
                H[held + k] = self.table.times(new[k].reshape(self.size), angle).ravel()
            last, held = held, held + count
            G[:held, last:held] = dots(V[:held], H[last:held])
            G[last:held, :last] = G[:last, last:held].conj().T
            E, u = np.linalg.eigh((G[:held, :held] + G[:held, :held].conj().T) / 2)
            E, u = E[:block], u[:, :block]
            for k in range(0, size, 1 << 17):           # what is left over, and with it the next states to try
                new[:block, k:k + (1 << 17)] = u.T.astype(np.complex64) @ H[:held, k:k + (1 << 17)] - (E[:, None] * u.T).astype(np.complex64) @ V[:held, k:k + (1 << 17)]
            off = np.linalg.norm(new, axis=1)
            if off[:many].max() < close and off[many] < 2 * close:
                break
            now = u
            if held + block > len(V):                   # begin anew with the lowest states of this round and of the round before
                both = np.linalg.qr(np.hstack([u, np.vstack([before, np.zeros((held - len(before), before.shape[1]))])]))[0]
                few = both.shape[1]
                mix_here(both.T, V, held), mix_here(both.T, H, held)
                G[:few, :few] = both.conj().T @ G[:held, :held] @ both
                held, now = few, both.conj().T @ u
            before = now
            for k in range(block):
                new[k] /= still - np.float32(E[k])
        else:
            raise RuntimeError(f"no level found, {off}")
        self.rounds = turn + 1
        del H, new
        mix_here(u.T, V, held)
        return E, V[:block].copy()

    def crossing(self, i, j, angle, odd_i, odd_j):
        """One electron from corner i to corner j at full strength: what it does to the parts at i and j, and its sign. odd: the number of ends there before."""
        e = next(e for e, x in enumerate(self.net.seams) if set(x) == {i, j})
        a, b = self.net.seams[e]
        half = [np.cos(x / 2) * np.eye(2) - 1j * way * np.sin(x / 2) * np.tensordot(tip, SIGMA, 1)
                for tip, way, x in zip(self.net.tips[e], (1 - 2 * (odd_i if a == i else odd_j), 2 * (odd_j if a == i else odd_i) - 1), angle[e] if np.ndim(angle) else (angle, angle))]
        return (1j if i == a else -1j) * self.s[e], dict(zip((a, b), half))

    def there(self, held, empty):
        """States with one electron, up, at each of the corners held and no other end there, and with nothing at the empty ones."""
        key = held, empty
        if key not in self.pick:
            t, n = self.table, self.net.n
            ok = np.ones(len(t.states), bool)
            for c in held:
                ok &= (t.at[c] == 1) & (t.states >> 2 * c & 1 == 1)
            for c in empty:
                ok &= t.at[c] == 0
            self.pick[key] = np.flatnonzero(ok)
        return self.pick[key]

    def counts(self, V, angle, steps, held, empty):
        """Three crossings one after the other between these states, held as before at the end: a table over the states, and what it is without the crossings."""
        odd = {c: 1 if c in held else 0 for c in held + empty}
        psi = V[self.there(held, empty)]                # ends, parts, one column for each of the lowest states
        out, sign = psi, 1
        for i, j in steps:
            x, turns = self.crossing(i, j, angle, odd[i], odd[j])
            sign, odd[i], odd[j] = sign * x, 1 - odd[i], 1 - odd[j]
            for c, m in turns.items():
                out = np.einsum("ij,rajbk->raibk", m, out.reshape(len(psi), 1 << c, 2, -1, V.shape[2])).reshape(psi.shape)
        flat = psi.reshape(-1, V.shape[2]).conj().T
        return sign * flat @ out.reshape(-1, V.shape[2]), flat @ psi.reshape(-1, V.shape[2])

    def trades(self, X, degrees):
        """For every wall of three corners, both ways round and each corner as the first: how much one alone counts, and two that trade beside it."""
        V, angle, rows = X.T.reshape(*self.size, -1), np.radians(degrees), []
        for one, two, three in itertools.permutations(range(self.net.n), 3):
            if not {tuple(sorted(x)) for x in ((one, two), (two, three), (three, one))} <= {tuple(sorted(x)) for x in self.net.seams}:
                continue
            both, B = self.counts(V, angle, ((two, three), (one, two), (three, one)), (one, two), (three,))
            alone, A = self.counts(V, angle, ((one, two), (two, three), (three, one)), (one,), (two, three))
            lone = np.sqrt((np.vdot(alone, alone) / np.vdot(A, A)).real)
            rows.append((one, two, three, float(lone), float((np.vdot(alone, both) / np.vdot(A, B)).real / lone)))
        return rows


def alike(price, step=.75):
    """The smallest whole foam at a third of a turn, worked without parts: ends that exclude, once with every set of ring signs that the parts can take. That is
    half of all 64 sets, told apart by the product of all ten signs, since every corner has four seams. For each half the levels for one corner and how often
    each is found, for the vacuum and with two electrons more."""
    net, out = NETS["whole"](), {}
    step, pair, _ = even(net, step)
    for half in (1, -1):
        seen = {}
        for s in itertools.product((1, -1), repeat=len(net.seams)):
            way = np.zeros((net.n,) * 2, int)
            for (a, b), x in zip(net.seams, s):
                way[a, b] = way[b, a] = x
            name = tuple(way[a, b] * way[b, c] * way[a, c] for a, b, c in itertools.combinations(range(net.n), 3))
            if np.prod(s) == half and name not in seen:
                w = levels(net, s, step, pair, np.full(net.n, price))
                seen[name] = w[w < 0].sum() / net.n + 2 * price, w[w > 0][:2].sum() / net.n
        assert len(seen) == 32
        out[half] = [sorted(collections.Counter(round(float(v + more * x), 4) for v, x in seen.values()).items()) for more in (0, 1)]
    return out


def levels(net, s, step, pair, price):
    """All levels of one free end: electrons, and the places that positrons leave (as co_settle.exclude)."""
    n = net.n
    h = np.diag(np.r_[np.repeat(price, 2), -np.repeat(price, 2)]).astype(complex)
    for e, (a, b) in enumerate(net.seams):
        for f, t in ((0, -step[e]), (2 * n, step[e])):
            for i, j in ((a, b), (b, a)):
                h[f + 2 * j:f + 2 * j + 2, f + 2 * i:f + 2 * i + 2] += t * s[e] * np.eye(2)
        for i, j, sign in ((a, b, 1), (b, a, -1)):
            x = sign * s[e] * pair[e] * net.turn[e]
            h[2 * i:2 * i + 2, 2 * n + 2 * j:2 * n + 2 * j + 2] += x
            h[2 * n + 2 * j:2 * n + 2 * j + 2, 2 * i:2 * i + 2] += x.conj().T
    return np.linalg.eigvalsh(h)


def foam(which, voxels=16):
    """A foam in a box as a net of its corners. At each corner the four seams are taken at 109.47 degrees, turned to lie as near to its straight seams as they can."""
    x = straight(which, voxels)
    way = x.way / np.linalg.norm(x.way, axis=1)[:, None]
    net = Net(x.n, [tuple(int(c) for c in e) for e in x.ends], list(way))
    tips = [[None, None] for _ in net.seams]
    for c, ports in enumerate(x.ports):
        u, _, v = np.linalg.svd(np.array(FOUR).T @ np.array([side * way[e] for e, _, side in ports]))
        for (e, _, side), t in zip(ports, np.array(FOUR) @ u @ v):
            tips[e][0 if side > 0 else 1] = side * t
    net.tips = [tuple(t) for t in tips]
    return net


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    word = [x for x in arg if x.isalpha() and x not in NETS]
    if what == "kept":
        net, more, price, which, many = NETS[arg[0]](), int(arg[1]), float(arg[2]), int(arg[3]), int(arg[4])
        s, orbit = classes(net)[which]
        piece, last, rows = Kept(net, more, price, s, own=1 if "plus" in word else 0 if "room" in word else -1, draw=7 if "drawn" in word else None), None, []
        for x in map(float, [x for x in arg[5:] if x not in word]):
            if rows and x == rows[0]["angle"]:
                last = first
                continue
            E, more_of = piece.lowest(x, last, many, close=.003 if "tight" in word else .02)
            X = more_of[:many]
            low = int(np.sum(E < E[0] + HOLD))
            kept = None if last is None else float(np.linalg.norm(dots(last[:many], X)) ** 2 / many)
            rows.append(dict(angle=x, level=float(E[0]) / net.n, above=[float(y - E[0]) for y in E], low=low, next=float(E[many] - E[many - 1]), kept=kept, rounds=piece.rounds))
            tell = ""
            if more == 2:
                t = piece.trades(X, x)
                a, b = np.array([r[3] for r in t]), np.array([r[4] for r in t])
                rows[-1].update(trades=t)
                tell = f"; one alone counts {a.min():.2f} to {a.max():.2f}, two that trade {b.min():.2f} to {b.max():.2f} beside it, mean {b.mean():.2f}"
            print(f"{' '.join([arg[0]] + word)}, {more} more, price {price:g}, signs {which}, {x:g} degrees: {rows[-1]['level']:.4f}, {low} alike, the lowest {many} within {E[many - 1] - E[0]:.3f}, the next {E[many] - E[many - 1]:.3f} above"
                  + ("" if last is None else f", kept {kept:.3f}") + tell, flush=True)
            last, first = more_of, more_of if last is None else first
            save(f"loose_kept_{'_'.join(arg)}.json", dict(piece=arg[0], more=more, price=price, signs=s, alike=orbit, many=many, word=word, rows=rows))
    elif what == "crooked":
        net, more, price, which, many = NETS[arg[0]](), int(arg[1]), float(arg[2]), int(arg[3]), int(arg[4])
        s, orbit = classes(net)[which]
        straight_tips, rows = net.tips, []
        for draw in range(int(arg[5])):
            net.tips = straight_tips
            piece = Kept(net, more, price, s, own=1 if "plus" in word else 0 if "room" in word else -1)
            exact = piece.lowest(120., None, many)[1][:many] if draw == 0 else exact
            angle = piece.crooked(draw, float(arg[6]))
            E, X = piece.lowest(angle, exact, many)
            t = np.array([r[3:] for r in piece.trades(X[:many], angle)]) if more == 2 else np.zeros((1, 2))
            rows.append(dict(draw=draw, level=float(E[0]) / net.n, next=float(E[many] - E[many - 1]), kept=float(np.linalg.norm(dots(exact, X[:many])) ** 2 / many), alone=[float(t[:, 0].min()), float(t[:, 0].max())],
                             trade=[float(t[:, 1].min()), float(t[:, 1].max()), float(t[:, 1].mean())]))
            r = rows[-1]
            print(f"{' '.join([arg[0]] + word)}, {more} more, price {price:g}, signs {which}, draw {draw}: {r['level']:.4f}, the next {r['next']:.3f} above, {r['kept']:.3f} of what it is at a third of a turn; "
                  f"one alone {r['alone'][0]:.2f} to {r['alone'][1]:.2f}, two that trade {r['trade'][0]:.2f} to {r['trade'][1]:.2f}, mean {r['trade'][2]:.2f}", flush=True)
            save(f"loose_crooked_{'_'.join(arg)}.json", dict(piece=arg[0], more=more, price=price, signs=s, tilt=float(arg[6]), word=word, rows=rows))
    elif what == "alike":
        rows = {x: alike(float(x)) for x in arg}
        for x, r in rows.items():
            for half, (vacuum, two) in r.items():
                print(f"price {x}, product of the ring signs {half:+d}: vacuum {vacuum}; two more {two}", flush=True)
        save("loose_alike.json", {x: {str(h): v for h, v in r.items()} for x, r in rows.items()})
    elif what == "many":
        net = foam(arg[0])
        pulls, W = Many(net, np.full(len(net.seams), .75), np.ones(len(net.seams)), np.full(net.n, 3.)), lambda x: overlap(net, x)
        rows = []
        for x in map(float, arg[1:]):
            E, got = pulls.level(None, np.radians(x), np.ones(len(net.seams)))
            k = pulls.ends(got)[1]                      # what the ends pull with, seam by seam, and from it the levels of the corners' windings
            M, V = np.zeros((4 * net.n,) * 2), W(np.radians(x))
            for e, (a, b) in enumerate(net.seams):
                M[4 * b:4 * b + 4, 4 * a:4 * a + 4] += k[e] * np.outer(V[e][1], V[e][0])
            w = np.abs(np.linalg.eigvalsh(1j * (M - M.T)))
            g = (1 + 2 * np.cos(np.radians(x))) / 3
            rows.append(dict(angle=x, level=E, weakest_seam=float(abs(got).min()), pull=[float(abs(k).min()), float(abs(k).max())], windings=float(w.min()), least=float(abs(k).min()) * min(1 - g, 1 + 3 * g)))
            print(f"foam {arg[0]}, {net.n} corners, {x:g} degrees: {E:.4f}; every seam pulls with at least {abs(k).min():.3f}, the windings' lowest level {w.min():.4f}, by hand at least {rows[-1]['least']:.4f}", flush=True)
        save(f"loose_many_{'_'.join(arg)}.json", rows)
