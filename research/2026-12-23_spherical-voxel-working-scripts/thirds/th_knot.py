"""Closed lines: the states of a knotted line, what goes through an opening, and what a line leaves on the boundary between voxels and gaps.
A direction without head or tail, or a sign of charge, comes back reversed when it is carried once round the line. Each piece of the line then has an angle; where the line passes under itself the two under pieces are mirror images of each other in the piece above, x + y = 2 z in whole turns.
Closed polygons only, no weights and no motion. Writes knot.json here."""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); T = np.arange(360) * 2 * math.pi / 360 + .004


def winding(turns, through):
    """A line on a ring, twice as far round as the ring is thick: turns times the long way, while it goes through the opening so many times."""
    return np.c_[(2 + np.cos(through * T)) * np.cos(turns * T), (2 + np.cos(through * T)) * np.sin(turns * T), np.sin(through * T)]


c, s, o = np.cos(T), np.sin(T), 0 * T; LONG = [np.c_[2 * c, s, o], np.c_[o, 2 * c, s], np.c_[s, o, 2 * c]]; far = 6 * (1 - np.cos(T))           # three long rings in three square planes
OUT = np.array([1., 1, 1]) / 3 ** .5; SIDE = np.array([1., -1, 0]) / 2 ** .5; THREAD = np.outer(3 * s, OUT) + np.outer(far, SIDE) + np.array([.02, .03, -.05])    # through the middle along the turn of a third, closed outside
SHAPES = {"a plain ring": [np.c_[c, s, o]], "two linked rings": [np.c_[c, s, o], np.c_[1 + c, o, s]], "(2,3)": [winding(2, 3)], "figure-eight": [np.c_[(2 + np.cos(2 * T)) * np.cos(3 * T), (2 + np.cos(2 * T)) * np.sin(3 * T), np.sin(4 * T)]], "(2,5)": [winding(2, 5)],
          "Borromean rings": LONG, "the neutron's four rings": LONG + [THREAD], "three rings with one through all three": [np.c_[c, s, o + z] for z in (-1, 0, 1)] + [np.outer(4 * s, [0, 0, 1.]) + np.outer(far, [1., 0, 0]) + np.array([.02, .03, 0])]}


def crossings(lines, view):
    """Where the lines cross each other as seen from one side: (upper line, how far along it, lower line, how far along it, sense)."""
    q = np.linalg.qr(np.c_[view, np.eye(3)[:, :2]])[0]; q *= np.linalg.det(q); up = q[:, 0] * np.sign(q[:, 0] @ view); flat = np.c_[q[:, 1], np.cross(up, q[:, 1])]; out = []
    P = [x @ flat for x in lines]; Z = [x @ up for x in lines]
    for a in range(len(lines)):
        for b in range(a, len(lines)):
            p, r = P[a], np.roll(P[a], -1, 0) - P[a]; u, v = P[b], np.roll(P[b], -1, 0) - P[b]; d = r[:, None, 0] * v[None, :, 1] - r[:, None, 1] * v[None, :, 0]; w = u[None] - p[:, None]
            t = (w[..., 0] * v[None, :, 1] - w[..., 1] * v[None, :, 0]) / np.where(d == 0, 1, d); k = (w[..., 0] * r[:, None, 1] - w[..., 1] * r[:, None, 0]) / np.where(d == 0, 1, d); hit = (d != 0) & (t >= 0) & (t < 1) & (k >= 0) & (k < 1)
            for i, j in zip(*np.nonzero(hit)):
                if a == b and (j <= i + 1 or (i == 0 and j == len(p) - 1)): continue
                za = Z[a][i] + t[i, j] * (np.roll(Z[a], -1)[i] - Z[a][i]); zb = Z[b][j] + k[i, j] * (np.roll(Z[b], -1)[j] - Z[b][j]); sense = int(np.sign(d[i, j]) * np.sign(za - zb))
                out.append((a, i + t[i, j], b, j + k[i, j], sense) if za > zb else (b, j + k[i, j], a, i + t[i, j], sense))
    return out


def smith(m):
    """The whole numbers on the diagonal once rows and columns are combined, each dividing the next."""
    m = [list(map(int, r)) for r in m]; out = []
    while m and m[0]:
        spots = [(abs(x), i, j) for i, r in enumerate(m) for j, x in enumerate(r) if x]
        if not spots: return out + [0] * min(len(m), len(m[0]))
        _, i, j = min(spots); m[0], m[i] = m[i], m[0]
        for r in m: r[0], r[j] = r[j], r[0]
        p = m[0][0]; clean = True
        for r in m[1:]:
            f = r[0] // p; r[:] = [x - f * y for x, y in zip(r, m[0])]; clean &= r[0] == 0
        for k in range(1, len(m[0])):
            f = m[0][k] // p
            for r in m: r[k] -= f * r[0]
            clean &= m[0][k] == 0
        if not clean: continue
        bad = next((r for r in m[1:] if any(x % p for x in r)), None)
        if bad: m[0] = [x + y for x, y in zip(m[0], bad)]; continue
        out.append(abs(p)); m = [r[1:] for r in m[1:]]
    return out


def states(lines, view):
    """How many states at rest there are, and in what steps: the numbers over one are the whole parts of a turn that the angles come in."""
    x = crossings(lines, view); under = [sorted(t for _, _, b, t, _ in x if b == a) for a in range(len(lines))]; first = np.cumsum([0] + [max(1, len(u)) for u in under]); piece = lambda a, t: int(first[a] + (sum(v < t for v in under[a]) % max(1, len(under[a])))); m = np.zeros((len(x), first[-1]), int)
    for row, (a, t, b, r, _) in zip(m, x): k = under[b].index(r); n = len(under[b]); row[piece(a, t)] += 2; row[first[b] + k] -= 1; row[first[b] + (k + 1) % n] -= 1
    d = smith(m[:, 1:]) if len(x) else []; d += [0] * (first[-1] - 1 - len(d)); link = {(a, b): sum(q[4] for q in x if {q[0], q[2]} == {a, b}) // 2 for a in range(len(lines)) for b in range(a + 1, len(lines))}
    return {"crossings": len(x), "steps": [k for k in d if k != 1], "states": int(np.prod([k for k in d if k])) if 0 not in d else "endless", "times linked": {f"{a + 1} and {b + 1}": v for (a, b), v in link.items()}}


def through(disk, line):
    """How often a line goes through a flat opening, with its sense and without. The opening is a closed flat polygon."""
    mid = disk.mean(0); n = np.cross(disk[0] - mid, disk[90] - mid); n /= np.linalg.norm(n); e = disk[0] - mid; e /= np.linalg.norm(e); f = np.cross(n, e); D = np.c_[(disk - mid) @ e, (disk - mid) @ f]; h = (line - mid) @ n; g = np.roll(h, -1); at = np.nonzero(h * g < 0)[0]; signed = count = 0
    for i in at:
        x = line[i] + h[i] / (h[i] - g[i]) * (np.roll(line, -1, 0)[i] - line[i]) - mid; p = np.array([x @ e, x @ f]); a = D - p; b = np.roll(a, -1, 0); turn = np.arctan2(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0], (a * b).sum(1)).sum()
        if abs(turn) > 3: signed += int(np.sign(g[i] - h[i])); count += 1
    return signed, count


def boundary(x):
    """Positive on the voxels' side of the boundary of the four-port net and negative on the gaps'."""
    x = np.asarray(x); return np.prod(np.cos(x), -1) - np.prod(np.sin(x), -1)


if __name__ == "__main__":
    r = np.random.default_rng(12); out = {"states": {}, "openings": {}, "on the boundary": {}}
    for name, lines in SHAPES.items():
        got = [states(lines, r.normal(size=3)) for _ in range(6)]; assert all((g["states"], sorted(g["steps"]), g["times linked"]) == (got[0]["states"], sorted(got[0]["steps"]), got[0]["times linked"]) for g in got), got; out["states"][name] = {**got[0], "crossings seen from six sides": [g["crossings"] for g in got]}; print(name, out["states"][name])
    for name in ("Borromean rings", "the neutron's four rings"): out["openings"][name] = {f"through ring {i + 1}": {f"line {j + 1}": through(d, x) for j, x in enumerate(SHAPES[name]) if j != i} for i, d in enumerate(LONG)}
    middle = np.c_[2 * c, 2 * s, o]                                                              # the middle of the ring that a winding lies on
    for name in ("(2,3)", "(2,5)"): out["openings"][name] = {"through its own opening": through(middle, SHAPES[name][0])}
    out["openings"]["(3,2), the same knot laid the other way"] = {"through its own opening": through(middle, winding(3, 2))}; print(out["openings"])
    for name in ("a plain ring", "(2,3)", "(2,5)", "Borromean rings", "the neutron's four rings"):
        left, single = [], []
        for _ in range(20):
            q = np.linalg.qr(r.normal(size=(3, 3)))[0]; size = r.uniform(.5, 6); place = r.uniform(0, 2 * math.pi, 3); total = 0
            for line in SHAPES[name]:
                y = size * line @ q + place; fine = np.concatenate([y + k / 40 * (np.roll(y, -1, 0) - y) for k in range(40)]).reshape(40, -1, 3).transpose(1, 0, 2).reshape(-1, 3); side = boundary(fine) > 0; step = np.roll(side, -1).astype(int) - side; total += int(step.sum()); single.append(int(abs(step).sum()))
            left.append(total / 3)
        out["on the boundary"][name] = {"thirds left, twenty placings": left, "crossings, least and most for one line": [min(single), max(single)]}; print(name, set(left), min(single), max(single))
    json.dump(out, open(os.path.join(HERE, "knot.json"), "w"), indent=1)
