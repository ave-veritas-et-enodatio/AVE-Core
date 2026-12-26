"""What may two ends do at one and the same corner, and what electron comes out if there is room for one only? (questions 158 and 159, Q1984 to Q1994)

Usage: co_room.py check                                       against what is known: free ends, ends that share, and the parts written out
       co_room.py best net step price second [part of]        the vacuum at a third of a turn and at nought, for every set of signs (Q1984, Q1985, Q1991, Q1994)
       co_room.py some net step price second ways set ...     the same for these sets of wall signs only, ways to close as 3,7 (Q1990)
       co_room.py sorts net step price second [part of]       at nought only, one set of signs of each sort: sets alike by a turn have the same levels with room for one
       co_room.py light net step second price ...             one electron more than the vacuum has, over the price (Q1988, Q1989, Q1993)
       co_room.py runs net step price second wave ...         the same electron as a wave: its level over the wave number, three ways round (Q1992)
At a third of a turn the corners' parts can be left out: an end then counts a minus for every end that stands at an earlier corner, and only for those.
At nought crossings are plain and leave a footprint, as in co_settle.py; a positron steps with the electron's sign (1) or with the other one (-1).
second: what the second end at one corner costs, the third twice that, and so on. "one": a corner has room for one end only. "pauli": no cost, and two
different ends at one corner count a minus, too (free ends). "halves": only up and down of one charge do (their halves cancel, the one way that no turn of
the foam can tell from another), an electron and a positron count a plus. Never two of one sort at one corner.
One kind of particle and its opposite, two spins. Unit: a pair. Vacuum: energy for one corner. Electron: in full, all signs +, so that a wave alike at
every corner fits in; there free ends come down to the vacuum's level where the price is that of the steps.
"""
import itertools
import sys

import numpy as np
import scipy.sparse as sp

from co_angle import NETS, Turning, apart
from co_common import save
from co_settle import Share, even, exclude, lowest


class Ends:
    """All states with so many electrons more than positrons. The moves are listed once; strengths and signs are filled in."""

    def __init__(self, net, second, more=0, turned=True):
        self.net, self.turned, self.second, n = net, turned, second if isinstance(second, float) else 0., net.n
        self.minuses = {"pauli": lambda f: range(f), "halves": lambda f: [f - 1] if f % 2 else []}.get(second, lambda f: [])          # sorts that count for f at its own corner
        sort = [f + k for f in (0, 2 * n) for k in (0, 1)]              # electron up, down, positron up, down: bit at corner 0, two further on for the next
        if second == "one":
            st = np.zeros(1, np.int64)
            for c in range(n):
                st = (st[:, None] + np.array([0] + [1 << k + 2 * c for k in sort])).ravel()
            st.sort()
        else:
            st = np.arange(1 << 4 * n, dtype=np.int64)
        many = [sum((st >> k & 1).astype(np.int8) for k in range(f, f + 2 * n)) for f in (0, 2 * n)]
        self.states = st = st[many[0] - many[1] == more]
        self.at = [sum((st >> k + 2 * c & 1).astype(np.int8) for k in sort) for c in range(n)]
        self.moves, place, code, rows = [], [], [], []                  # (ends that go, ends that come, seam, what)
        for e, (a, b) in enumerate(net.seams):
            for name, f in (("electron", 0), ("positron", 2 * n)):
                for k in (0, 1):
                    self.moves += [((f + 2 * a + k,), (f + 2 * b + k,), e, (name, 0, 0, 0)), ((f + 2 * b + k,), (f + 2 * a + k,), e, (name, 1, 0, 0))]
            for first, (i, j) in ((1, (a, b)), (-1, (b, a))):           # an electron at i and a positron at j, or both gone
                for k, l in itertools.product((0, 1), repeat=2):
                    if abs(net.turn[e][k, l]) > 1e-12:
                        both = (2 * i + k, 2 * n + 2 * j + l)
                        self.moves += [((), both, e, ("pair", 0, first, net.turn[e][k, l])), (both, (), e, ("pair", 1, first, net.turn[e][k, l]))]
        for lo in range(0, len(st), 100000):
            now, r, c, d = st[lo:lo + 100000], [], [], []
            before = np.cumsum([np.zeros(len(now), np.int8)] + [x[lo:lo + 100000] for x in self.at], 0) % 2
            for q, (gone, new, _, _) in enumerate(self.moves):
                ok = np.ones(len(now), bool)
                for k in gone:
                    ok &= now >> k & 1 == 1
                for k in new:
                    ok &= now >> k & 1 == 0
                to = now[ok] - sum(1 << k for k in gone) + sum(1 << k for k in new)
                at = np.searchsorted(st, to)
                there = st[np.minimum(at, len(st) - 1)] == to
                r.append(np.flatnonzero(ok)[there].astype(np.int32))
                c.append(at[there].astype(np.int32))
                d.append((2 * q + self.minus(now[ok][there], before[:, ok][:, there], gone, new) + np.zeros(there.sum(), np.int64)).astype(np.uint16))
            r = np.concatenate(r)
            o = np.argsort(r, kind="stable")
            place.append(np.concatenate(c)[o]), code.append(np.concatenate(d)[o]), rows.append(np.bincount(r, minlength=len(now)))
        self.place, self.code = np.concatenate(place), np.concatenate(code)
        self.start = np.r_[0, np.cumsum(np.concatenate(rows))].astype(np.int32)
        self.kind = np.complex64 if len(st) > 1e6 else np.complex128

    def minus(self, now, before, gone, new):
        """Odd if this move counts a minus: ends go one by one, then ends come, the last one first; each counts the ends that stand before it."""
        n, odd, done = self.net.n, 0, []
        for k in list(gone) + list(reversed(new)):
            f, c = k // (2 * n) * 2 + k % 2, k % (2 * n) // 2           # its sort and its corner
            odd = odd + (before[c] if self.turned else 0) + sum(self.turned and x < c or x == c and g in self.minuses(f) for x, g in done)
            odd = odd + sum(now >> g // 2 * 2 * n + 2 * c + g % 2 & 1 for g in self.minuses(f))
            done.append((c, f))
        return odd % 2

    def lowest(self, s, step, pair, price, mirror=1, run=None):
        """run: the phase that an electron takes up along each seam when all ends run; a positron takes up the opposite."""
        unit, amp, run = 1 if self.turned else 1j, np.zeros(2 * len(self.moves), complex), np.zeros(len(step)) if run is None else run
        for q, (_, _, e, (name, back, first, turn)) in enumerate(self.moves):
            x = unit * s[e] * {"electron": -step[e], "positron": -mirror * step[e], "pair": pair[e] * turn * (first if self.turned else 1)}[name]
            x = x * np.exp(1j * run[e] * {"electron": 1, "positron": -1, "pair": -first}[name])
            amp[2 * q], amp[2 * q + 1] = (np.conj(x), -np.conj(x)) if back else (x, -x)
        H = sp.csr_matrix((np.conj(amp).astype(self.kind)[self.code], self.place, self.start), shape=(len(self.states),) * 2)     # read by rows, so conjugate
        still = sum(p * a + self.second * a * (a - 1) / 2 for p, a in zip(price, self.at)).astype(np.float32 if self.kind == np.complex64 else float)
        return lowest(H, still, self.kind)


def numbers(words):
    """2 2.5 or -2:6:.25, which is from, to, by."""
    for w in words:
        a, b, c = (*map(float, w.split(":")),) if ":" in w else (float(w), float(w), 1.)
        yield from (round(a + k * c, 6) for k in range(int(round((b - a) / c)) + 1))


if __name__ == "__main__":
    what, arg = sys.argv[1], sys.argv[2:]
    if what == "check":
        net = NETS["four"]()
        step, pair, price = np.random.default_rng(158).uniform(.5, 1, 6), np.random.default_rng(159).uniform(.7, 1.3, 6), np.random.default_rng(160).uniform(1, 3, 4)
        free, share, room, plus = Ends(net, "pauli"), Ends(net, 0., turned=False), Ends(net, "one"), Ends(net, 1.5)
        old, parts, none = Share(net), Turning(net, 1, np.complex128), Turning(net, 0, np.complex128)
        for s in list(net.choices())[::3]:
            w = exclude(net, s, step, pair, price)[0]
            print(f"free ends {free.lowest(s, step, pair, price) / 4 - w:+.1e}; ends that share, positrons {[f'{share.lowest(s, step, pair, price, m) / 4 - old.energy(s, step, pair, price, m):+.1e}' for m in (1, -1)]}; "
                  f"room for one {room.lowest(s, step, pair, price) / 4 - apart(net, s, step, pair, price):+.1e}", flush=True)
        for name, a, b in (("a cost of 1.5, with parts and without", plus, parts), ("room for one, with parts and without", room, none)):
            b.ready((1,) * 6, step, pair, price, 1.5)
            got = [a.lowest(s, step, pair, price) / 4 for s in net.choices()]
            print(f"{name}: {b.level(120):.8f} is one of {sorted({round(x, 8) for x in got})}", flush=True)
    else:
        net, step, second = NETS[arg[0]](), float(arg[1]), arg[3] if what != "light" else arg[2]
        second, (steps, pair, _), rows = second if second in ("one", "pauli", "halves") else float(second), even(net, step), []
        if what == "light":
            prices, E = list(numbers(arg[3:])), []
            for more in (0, 1):                         # one table at a time, they are large
                table = Ends(net, second, more)
                E.append([table.lowest((1,) * len(steps), steps, pair, np.full(net.n, x)) for x in prices])
                del table
            for x, none, one in zip(prices, *E):
                rows.append(dict(price=x, vacuum=none / net.n, electron=one - none))
                print(" ".join(sys.argv[1:5]), {k: round(v, 5) for k, v in rows[-1].items()}, flush=True)
        elif what == "runs":
            price, E = np.full(net.n, float(arg[2])), []
            unit = np.linalg.norm(net.way[0])                               # wave numbers: phase along one seam's length
            waves = [(w, d, np.array([w * np.dot(d, v) / np.linalg.norm(d) / unit for v in net.way])) for w in numbers(arg[4:]) for d in ((1, 0, 0), (1, 1, 0), (1, 1, 1))]
            for more in (0, 1):
                table = Ends(net, second, more)
                E.append([table.lowest((1,) * len(steps), steps, pair, price, run=r) for _, _, r in waves])
                del table
            for (w, d, _), none, one in zip(waves, *E):
                rows.append(dict(wave=w, way=d, vacuum=none / net.n, electron=one - none))
                print(" ".join(sys.argv[1:6]), {k: round(v, 5) if isinstance(v, float) else v for k, v in rows[-1].items()}, flush=True)
        elif what == "sorts":
            price, sort, part, of = np.full(net.n, float(arg[2])), {}, int((arg + [0, 1])[4]), int((arg + [0, 1])[5])
            small = [(Ends(net, "one", turned=t), m) for t, m in ((True, 1), (False, 1), (False, -1))]
            for s in net.choices():
                sort.setdefault(tuple(round(t.lowest(s, steps, pair, price, m) / net.n, 6) for t, m in small), []).append(s)
            free = [exclude(net, s, steps, pair, price)[0] for s in net.choices()]
            print(" ".join(sys.argv[1:6]), f"{len(sort)} sorts; free ends: lowest {min(free):.4f}, mean {np.mean(free):.4f}", flush=True)
            table = Ends(net, second, turned=False)
            for k in sorted(sort, key=min)[part::of]:
                E = {m: table.lowest(sort[k][0], steps, pair, price, m) / net.n for m in (1, -1)}
                rows.append(dict(signs=sort[k][0], alike=len(sort[k]), room=k, nought=E))
                print("   ", len(sort[k]), "alike, room for one", k, {m: round(x, 5) for m, x in E.items()}, flush=True)
        else:
            price = np.full(net.n, float(arg[2]))
            for turned, mirror in ((True, 1), (False, 1), (False, -1)):
                table, by = Ends(net, second, turned=turned), net.sorted(1 if turned else 1j)
                if what == "best":
                    todo = [(k, w) for k in sorted(by) for w in range(len(by[k]))][int((arg + [0, 1])[4])::int((arg + [0, 1])[5])]
                else:
                    todo = [(k, int(w)) for k in arg[5:] for w in arg[4].split(",")]
                for k, w in todo:
                    rows.append(dict(turned=turned, mirror=mirror, walls=k, way=w, energy=table.lowest(by[k][w], steps, pair, price, mirror) / net.n))
                got = min((r for r in rows if (r["turned"], r["mirror"]) == (turned, mirror)), key=lambda r: r["energy"])
                print(" ".join(sys.argv[1:6]), "a third of a turn" if turned else f"nought, positrons {mirror:+d}", f"best {got['energy']:.5f}, walls {got['walls'] or 'none'}, way {got['way']}, of {len(todo)}", flush=True)
        save(f"room_{'_'.join(sys.argv[1:])}.json".replace("+", "p").replace("---", "mmm").replace(":", "to"), rows)
