"""Runs the sweep's own thirteen tests, unchanged, on the two new materials and on neat rows for comparison. The only addition
is two nets for its light bench: the one-shape order (with links alike, and with a lopsided part) and an icosahedral box."""
import sys, json, numpy as np, os
sys.path.insert(0, '/mnt/project-files/one-tile-order/scripts'); HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from engine import nets, sweep as W, judge as Jd, grade as Gr, software as S
import tests as Te, thelist as L
from materials.common import questions
def oneshape(size=1.0, cap=1.0, coil=1.0, seed=0, m=2):
    from chair_light import labels, build
    r = np.random.default_rng(seed); c = cap * (np.ones((7, 6)) if not seed else 2.0**r.uniform(-1, 1, (7, 6))); l = coil * (np.ones((7, 12)) if not seed else 2.0**r.uniform(-1, 1, (7, 12)))
    a, p, _ = labels(m); n = build(a, p, c, l, 'one-shape order, ' + ('links alike' if not seed else f'lopsided part, {2**m} cubes wide')).net; n.C = n.C * size; n.L = n.L * size; n.vec = n.vec * size; n.volume *= size**3; n.coil = coil if not seed else None; return n
def icosahedral(size=1.0, cap=1.0, coil=1.0, p=2, q=1):
    from ico import approximant
    X, w, box, _ = approximant(((p, q),) * 3); P = X + np.random.default_rng(0).normal(0, 1e-7 * box[0], X.shape); n = nets._from_points(P % box[0], float(box[0]), size, cap, coil, f'icosahedral order, box {p}/{q}'); n.C = np.maximum(n.C, 1e-14); return n
NETS = dict(cubes=lambda **k: nets.cubes(**k), oneshape=oneshape, icosahedral=icosahedral)
def bench(kind):
    if kind in Te._bench: return Te._bench[kind]
    ns = dict(cubes=[nets.cubes()], oneshape=[oneshape()], icosahedral=[icosahedral()])[kind]
    Te._bench[kind] = [dict(name=n.name, push=nets.push(n), **nets.light(n), **nets.counts(n)) for n in ns]; return Te._bench[kind]
Te.bench = bench
class _N:                                                                 # the tests look up a net's drawing by name: hand them ours
    def __getattr__(s, k): return getattr(nets, k)
src = open(os.path.join(HERE, 'tests.py')).read()
new = src.replace("dict(cubes=lambda **k: nets.cubes(**k), foam=lambda **k: nets.kelvin(**k))[m['net']]", "NETS[m['net']]"); assert new != src
g = Te.__dict__; keep = g['bench']; exec(compile(new, 'tests.py', 'exec'), g); g['bench'] = bench; g['NETS'] = NETS
if __name__ == '__main__':
    from materials import rows, onetile
    crit = json.load(open(os.path.join(HERE, 'criterion.json'))); S.LOOPS = crit.get('loops', 2); out = []
    for m in [rows.MATERIAL] + onetile.MATERIALS:
        gr, base = Jd.computed(m, crit); r = Jd.judge(m, crit); idx = [k for k, x in enumerate(gr['ids']) if x in L.BY]; brute = W.all_sets(gr['J'][idx]) if idx else W.all_sets(np.zeros((0, 1)))
        t = Te.run(m, crit, brute=brute, fresh=True); b = r['boxes']; c = {k: sum(o['final'] == k and o['kind'] == '26' for o in b.values()) for k in ('calibrate', 'calculate', 'follows', 'not shown', 'no place')}
        own = Jd.own_values(m, crit); ex = {k: (o['final'], o.get('trim')) for k, o in b.items() if o['kind'] == 'exact'}
        print('\n==', m['name']); print('  of the 26:', c, '| if the open lines ran:', {v: sum(o.get('if_ran') == v and o['kind'] == '26' for o in b.values()) for v in ('calibrate', 'calculate')}); print('  exact ones:', ex); print('  own settings that no measured number sets:', [o['name'] for o in own if o['cls'] == 'new'], '+ by hand:', [o['name'] for o in m['own']]); print('  trims:', [(s.id, s.trim) for s in m['settings'] if hasattr(s, 'trim')])
        for k, v in t.items(): print(f'   {k:4s} {Te.NAMES[k]:24s} {v[0]:8s} {v[1][:260]}')
        out.append(dict(id=m['id'], counts=c, tests={k: list(v) for k, v in t.items()}, exact={k: list(v) for k, v in ex.items()}, runs=[i for i, v in m['marks'].items() if v[0] in ('in', 'itself')]))
        print('  lines that run:', out[-1]['runs'], len(out[-1]['runs']), flush=True)
    n = oneshape(seed=2, m=3); x = nets.light(n) if n.coil else None
    json.dump(out, open('/mnt/project-files/one-tile-order/out/sweep-tests.json', 'w'), indent=1)
