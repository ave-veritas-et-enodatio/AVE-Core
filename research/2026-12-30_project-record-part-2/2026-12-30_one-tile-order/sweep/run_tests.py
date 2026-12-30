"""Runs the sweep's own twenty-one tests (version 8 of its rule) on the two new kinds, and on neat rows for comparison. Added to the sweep, in a private copy only:
two nets for its bench (the one-shape order with links alike and with a lopsided part, an icosahedral box), their own noise, and what onetile.py names at its end
for "at rest", "where could a new number be read", "what was asked of its own drawing", "what do the trims stand for" and "strain or flow". Two lines of tests.py name the nets of the sweep, so they are pointed at the wider list. The bench's check of
each wall and seam against its own shape is run on the icosahedral box, with one over the coil in place of the coil (see shape). On the one-shape order all links are alike by hand, so there it's left out and said so."""
import sys, json, numpy as np, os
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts'); HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); OUT = '/mnt/project-files/one-tile-order/out/'
from engine import nets, sweep as W, judge as Jd, grade as Gr, software as S, assume as As
import tests as Te, thelist as L, atrest as Ar, regime as Re, flow as Fl, typed as Ty
def oneshape(size=1.0, cap=1.0, coil=1.0, seed=0, m=2):
    from chair_light import labels, build
    r = np.random.default_rng(seed); c = cap * (np.ones((7, 6)) if not seed else 2.0**r.uniform(-1, 1, (7, 6))); l = coil * (np.ones((7, 12)) if not seed else 2.0**r.uniform(-1, 1, (7, 12)))
    a, p, _ = labels(m); n = build(a, p, c, l, 'one-shape order, ' + ('links alike' if not seed else f'lopsided part, {2**m} cubes wide')).net; n.C = n.C * size; n.L = n.L * size; n.vec = n.vec * size; n.volume *= size**3; n.coil = coil if not seed else None; return n
def icosahedral(size=1.0, cap=1.0, coil=1.0, p=2, q=1, nudge=1e-7):
    from ico import approximant
    X, w, box, _ = approximant(((p, q),) * 3); P = X + np.random.default_rng(0).normal(0, nudge * box[0], X.shape); n = nets._from_points(P % box[0], float(box[0]), size, cap, coil, f'icosahedral order, box {p}/{q}'); n.C = np.maximum(n.C, 1e-14); return n
def quiet(net, m=4, cut=1e-5):
    """light's own noise for each part, over hbar c / width, with walls of no area taken out (they hold no charge, so they add no beats)"""
    C = net.C; z = C < cut * np.median(C); a = ~z; w = 1 / np.sqrt(C[a]); tot = 0; g = (np.arange(m) + 0.5) / m * 2 * np.pi
    for x in g:
        for y in g:
            for t in g:
                K = nets.curl(net, np.array([x, y, t])); M = K.conj().T @ ((1 / net.L)[:, None] * K); A = M[np.ix_(a, a)]
                if z.any(): A = A - M[np.ix_(a, z)] @ np.linalg.pinv(M[np.ix_(z, z)], rcond=1e-6, hermitian=True) @ M[np.ix_(z, a)]
                A = w[:, None] * A * w[None]; tot += np.sqrt(np.abs(np.linalg.eigvalsh((A + A.conj().T) / 2))).sum()
    return tot / m**3 / 2 / net.n * (net.volume / net.n)**(1 / 3)
NETS = dict(cubes=lambda **k: nets.cubes(**k), oneshape=oneshape, icosahedral=icosahedral)
SMALL = dict(cubes=lambda **k: quiet(nets.cubes(**k), 24), oneshape=lambda **k: quiet(oneshape(**k), 6), icosahedral=lambda **k: quiet(icosahedral(p=1, q=1, **k), 4))
BENCH = dict(cubes=lambda: [nets.cubes()], oneshape=lambda: [oneshape()], icosahedral=lambda: [icosahedral()])
def shape(net):
    """the sweep's own check of each wall and seam against its shape (nets.shape), on a box whose points were nudged by 1 in 10 million to break ties. The nudge leaves
    walls and seams of no size, and such a seam's coil is endless. So walls are compared by their capacitor and seams by one over their coil, and all have to be there"""
    from scipy.spatial import Voronoi, cKDTree
    box = nets._cell(net); x = nets.places(net); g = np.array(np.meshgrid(*[range(-2, 3)] * 3)).reshape(3, -1).T; P = np.concatenate([x % box + s * box for s in g]); P = P[np.all((P > -box) & (P < 2 * box), 1)]
    V = Voronoi(P); at, val, seams = [], [], {}
    for (p, q), r in zip(V.ridge_points, V.ridge_vertices):
        if -1 in r: continue
        c = V.vertices[r]; d = P[q] - P[p]; o = c.mean(0); at.append((P[p] + P[q]) / 2); val.append(abs(np.cross(c - o, np.roll(c, -1, 0) - o).sum(0) @ d) / 2 / (d @ d))
        for e in zip(r, r[1:] + r[:1]): seams.setdefault(tuple(sorted(e)), set()).update((p, q))
    keep = [(P[list(t)], np.linalg.norm(V.vertices[e[0]] - V.vertices[e[1]])) for e, t in seams.items() if len(t) == 3]
    def far(where, mine, theirs_at, theirs):
        theirs_at, theirs = np.array(theirs_at), np.array(theirs); dist, i = cKDTree(theirs_at).query(where % box); same = np.all((theirs_at >= 0) & (theirs_at < box), 1).sum() == len(mine)
        return np.abs(mine - theirs[i]).max() / mine.mean() if same and dist.max() < 1e-6 * box.max() else np.inf
    mid = np.array([np.mean([x[net.tail[l]] + s * box + net.vec[l] / 2 for l, _, s in lp], 0) for lp in net.loops])
    return max(far(x[net.tail] + net.vec / 2, net.C, at, val), far(mid, 1 / net.L, [t.mean(0) for t, _ in keep], [l / (np.linalg.norm(np.cross(t[1] - t[0], t[2] - t[0])) / 2) for t, l in keep]))
_noise = {}
def noise(kind):
    if kind not in _noise: _noise[kind] = SMALL[kind]()
    return _noise[kind] * S.HB * S.C / 1e-31
def bench(kind):
    if kind not in Te._bench: Te._bench[kind] = [dict(name=n.name, push=nets.push(n), lag=nets.lag(n), shape=shape(n) if kind == 'icosahedral' else 0.0, **nets.wired(n), **nets.light(n), **nets.counts(n), **still(n)) for n in BENCH[kind]()]
    return Te._bench[kind]
def still(n):
    """the still bench of version 8 (engine/still.py). In the icosahedral box some walls have no area at all, their beats run too fast for the bench's steps, and it turns such a net away. So there every part is
    nudged by 1 part in 1,000 of the box: the rule for walls and seams holds on any points"""
    return Fl.on_net(icosahedral(nudge=1e-3) if n.name.startswith('icosahedral') else n)
def on_bench(x):
    w, off = on_bench0(x); return (w.replace('every wall and seam is what its own shape says, by another program', 'walls and seams not held against a shape, because they are all alike by hand') if x['name'].startswith('one-shape') else w), off
src = open(os.path.join(HERE, 'tests.py')).read(); new = src
for a, b in (("dict(cubes=lambda **k: nets.cubes(**k), foam=lambda **k: nets.kelvin(**k))[m['net']]", "NETS[m['net']]"), ("noise('cubes' if m.get('net') == 'cubes' else 'kelvin')", "noise(m['net'])")): assert new.count(a) == 1, a; new = new.replace(a, b)
g = Te.__dict__; exec(compile(new, 'tests.py', 'exec'), g); on_bench0 = g['on_bench']; g.update(bench=bench, noise=noise, NETS=NETS, on_bench=on_bench)
if __name__ == '__main__':
    from materials import rows, onetile
    from build import _pack
    import answer as An
    before = Ty.shared(); Ty.was()
    Ar.REST.update(onetile.REST); Re.READ_AT.update(onetile.READ_AT); Re.READS.update(onetile.READS); L.ASKED.update(onetile.ASKED2); An.TRIMS.update(onetile.TRIMS); Fl.OF.update(onetile.FLOW); Re.VALUES.update(onetile.VALUES)
    # version 8 keeps a list of every typed value, so that a changed one shows (typed.py). What the two orders add is put on that list here, in this private copy: only what's new, and nothing of the sweep's own may differ
    after = Ty.shared(); lost = [k for k in before if after.get(k) != before[k]]; assert not lost, lost[:5]; Ty.was().update({k: v for k, v in after.items() if k not in before}); [Ty.was().update(Ty.of(m)) for m in onetile.MATERIALS]
    for k in ('oneshape', 'icosahedral'): Ar._net[k] = SMALL[k](size=2.0) / 2 / (noise(k) / (S.HB * S.C / 1e-31))      # a part twice as wide: how much of its noise is left
    crit = json.load(open(os.path.join(HERE, 'criterion.json'))); S.LOOPS = crit.get('loops', 2); out = []; say = lambda *a: print(*a, flush=True); say('the sweep\'s rule, version', crit['version'])
    for m in [rows.MATERIAL] + onetile.MATERIALS:
        gr, base = Jd.computed(m, crit); r = Jd.judge(m, crit); sheet = Jd.sheet(m, gr); brute = W.all_sets(sheet) if len(sheet) else W.all_sets(np.zeros((0, 1)))
        t = Te.run(m, crit, brute=brute, fresh=True); b = r['boxes']; c = {k: sum(o['final'] == k and o['kind'] == '26' for o in b.values()) for k in ('calibrate', 'calculate', 'follows', 'tied', 'not shown', 'no place')}
        own = Jd.own_values(m, crit); ex = {k: (o['final'], o.get('trim')) for k, o in b.items() if o['kind'] == 'exact'}; p = _pack(m, crit); p['tests'] = {k: list(v) for k, v in t.items()}; reg = Re.regime(p); pl = As.place(m)
        say('\n==', m['name']); say('  of the 26:', c, '| calibrated:', [k for k, o in b.items() if o['final'] == 'calibrate' and o['kind'] == '26'], '| if the open lines ran:', {v: sum(o.get('if_ran') == v and o['kind'] == '26' for o in b.values()) for v in ('calibrate', 'calculate')})
        say('  exact ones:', ex); say('  new settings:', [o['name'] for o in own if o['cls'] == 'new'], '+ by hand:', [(o['name'], o['cls']) for o in m['own']]); say('  what is left with one borrowed law, or none:', {k: v['calibrate'] for k, v in As.slots(m, crit).items()})
        say('  regime:', reg['met'], 'of', reg['of'], 'readings met,', reg['open'], 'open, missed', reg['missed'], '| lines that run in full', reg['full'], 'in part', reg['part'], 'out', reg['out'], '| new numbers', reg['new'], 'readable inside it:', reg['here'], '| could predict:', reg['could'])
        for k, v in t.items(): say(f'   {k:4s} {Te.NAMES[k]:24s} {v[0]:8s} {v[1][:420]}')
        tally = {w: sum(v[0] == w for v in t.values()) for w in ('pass', 'hand', 'not run', 'fail')}; say('  tests:', tally)
        out.append(dict(id=m['id'], rule=crit['version'], counts=c, tests={k: list(v) for k, v in t.items()}, tally=tally, exact={k: list(v) for k, v in ex.items()}, lines={str(i): v[0] for i, v in m['marks'].items()}, regime={k: reg[k] for k in ('met', 'of', 'trims', 'sets', 'missed', 'open', 'full', 'part', 'out', 'new', 'here', 'could')}))
    json.dump(out, open(OUT + 'sweep-tests.json', 'w'), indent=1)
