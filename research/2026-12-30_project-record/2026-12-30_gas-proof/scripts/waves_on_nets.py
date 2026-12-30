"""S6b, written after the independent check: count loops, then WORK OUT THE WAVES, and see if the count says how many light-like waves run.
A net of parts with links. Each link holds a capacitor, each chosen ring of links a coil (all alike, value 1). Waves with phase exp(i k.x):
the squares of their pitches are the eigenvalues of (ring matrix)* (ring matrix). Noughts that come from shifting all links at one part don't count.
Light-like = pitch goes to nought in step with k. Heavy = pitch stays up as k goes to nought. Still = nought at every k."""
import numpy as np, itertools
def build(cell, pos, links): return dict(cell=np.array(cell, float), pos=np.array(pos, float), links=links)     # link: (a, b, shift of b's cell)
def near(cell, pos, count):
    """links to the nearest neighbors, each taken once"""
    cell, pos = np.array(cell, float), np.array(pos, float); out = []; best = None; found = []
    for a in range(len(pos)):
        for b in range(len(pos)):
            for s in itertools.product((-2, -1, 0, 1, 2), repeat=3):
                d = np.linalg.norm(pos[b] + np.array(s) @ cell - pos[a])
                if d > 1e-9: found.append((round(d, 6), a, b, s))
    dmin = min(x[0] for x in found)
    for d, a, b, s in found:
        if d < dmin*1.001 and ((a, b, s) > (b, a, tuple(-x for x in s))): out.append((a, b, s))
    assert len(out)*2 == count*len(pos), (len(out), count)
    return build(cell, pos, out)
def rings(net, length):
    """all rings of the given length without a short cut, up to a shift"""
    adj = {}
    for i, (a, b, s) in enumerate(net['links']):
        adj.setdefault(a, []).append((i, 1, b, s)); adj.setdefault(b, []).append((i, -1, a, tuple(-x for x in s)))
    seen, out = set(), []
    def go(path, a, cellnow, start, used):
        if len(path) == length:
            if a == start and cellnow == (0, 0, 0):
                at = [(l, tuple(c)) for l, sg, c in path]; m = min(c for l, c in at)
                shifts = [frozenset((l, tuple(np.subtract(c, c0))) for l, c in at) for l0, c0 in at]
                key = min(tuple(sorted(x)) for x in shifts)
                if key not in seen: seen.add(key); out.append(list(path))
            return
        for l, sg, b, s in adj[a]:
            nxt = tuple(np.add(cellnow, s)); base = cellnow if sg == 1 else nxt
            if (l, base) in used: continue
            node = (b, nxt)
            if node in [x for x in go.nodes] and not (len(path) == length - 1 and node == (start, (0, 0, 0))): continue
            go.nodes.append(node); go(path + [(l, sg, base)], b, nxt, start, used | {(l, base)}); go.nodes.pop()
    for a in range(len(net['pos'])):
        go.nodes = [(a, (0, 0, 0))]; go([], a, (0, 0, 0), a, frozenset())
    return out
def pitches(net, rs, k):
    C = np.zeros((len(rs), len(net['links'])), complex)
    for r, path in enumerate(rs):
        for l, sg, base in path: C[r, l] += sg*np.exp(1j*np.dot(k, np.array(base) @ net['cell']))
    return np.sort(np.sqrt(np.abs(np.linalg.eigvalsh(C.conj().T @ C))))
def report(nm, net, rs):
    L, N = len(net['links']), len(net['pos']); rng = np.random.default_rng(1); res = []
    for _ in range(4):
        e = rng.normal(size=3); e /= np.linalg.norm(e); a = pitches(net, rs, 1e-3*e); b = pitches(net, rs, 2e-3*e); still = pitches(net, rs, 0.7*e)
        light = int(np.sum((a > 1e-6) & (np.abs(b/np.maximum(a, 1e-30) - 2) < 0.02) & (a < 0.1))); zero = int(np.sum(still < 1e-7)); heavy = int(np.sum(a > 0.1)); res.append((light, heavy, zero - N))
    print("  %-46s parts %d, links %d, loops = links - parts = %d, rings with a coil %3d | light-like %d, heavy %d, still ones beyond the parts' own %d %s" % (nm, N, L, L - N, len(rs), *res[0], '' if len(set(res)) == 1 else '  (varies with direction: %s)' % res))
cub = near(np.eye(3), [[0, 0, 0]], 6); bcc = near([[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]], [[0, 0, 0]], 8); fcc = near([[0, .5, .5], [.5, 0, .5], [.5, .5, 0]], [[0, 0, 0]], 12)
dia = near([[0, .5, .5], [.5, 0, .5], [.5, .5, 0]], [[0, 0, 0], [.25, .25, .25]], 4)
bccc = [[-.5, .5, .5], [.5, -.5, .5], [.5, .5, -.5]]
srs = near(bccc, [[1/8, 1/8, 1/8], [3/8, 7/8, 5/8], [7/8, 5/8, 3/8], [5/8, 3/8, 7/8]], 3)
kel = near(bccc, [[.25, 0, .5], [.75, 0, .5], [.5, .25, 0], [.5, .75, 0], [0, .5, .25], [0, .5, .75]], 4)
print("A coil on every shortest ring (Kelvin foam: on its squares and its hexagons)")
report('cubes', cub, rings(cub, 4)); report('diamond', dia, rings(dia, 6)); report('three contacts each (srs)', srs, rings(srs, 10))
report('body-centered', bcc, rings(bcc, 4)); report('closest packing', fcc, rings(fcc, 3)); report('Kelvin foam', kel, rings(kel, 4) + rings(kel, 6))
print("Counter-cases")
flat = [r for r in rings(cub, 4) if len({l for l, sg, b in r}) == 2 and {l for l, sg, b in r} == set(sorted({x for q in rings(cub, 4) for x, _, _ in q})[:2])]
report('cubes, coils on one sort of ring only', cub, flat)
