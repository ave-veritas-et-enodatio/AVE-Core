"""Puts the saved numbers of all runs side by side, one block for each line of the test note."""
from ht_common import *
import glob, re
def load(n): return json.load(open(os.path.join(OUT, n+'.json')))
rows = {}
for f in glob.glob(os.path.join(OUT, 'two_*.json')):
    m = re.search(r'two_(\d)([ABC])_', f); rows.setdefault((m[1], m[2]), []).extend(json.load(open(f))['rows'])
short = total = 0; print('Q1854, Q1855: see same.txt\nQ1856, Q1857: two electrons')
for (z, m), R in sorted(rows.items()):
    assert len({r['draw'] for r in R}) == len(R)
    gap = min((r['next']-r['lowest'])/-r['lowest'] for r in R); L = [r['lift'] for r in R]; low = [r for r in R if r['lift'] < .05]; short += len(low); total += len(R)
    print('  %s voxels, make %s, %3d draws: next level at least %.3f up; an extra minus lifts by %.4f to %.3f, by strength of steps at least %s; under 0.05 in %d' % (z, m, len(R), gap, min(L), max(L), {t: round(min(r['lift'] for r in R if r['steps'] == t), 4) for t in (.3, 1., 3.)}, len(low)), end='')
    print('' if m == 'C' else '; S(S+1) at most %.0e, with the extra minus 2 in %s draws' % (max(r['spin'] for r in R), {t: '%d of %d' % (sum(abs(r['extra_spin']-2) < 1e-3 for r in R if r['steps'] == t), sum(r['steps'] == t for r in R)) for t in (.3, 1., 3.)}))
print('  under 0.05 in %d of %d draws' % (short, total))
print('Q1858: one electron held'); [print('  %d voxels, make %s: next level %.4f up' % (z, m, load('held_%d%s' % (z, m))['levels'][2]-load('held_%d%s' % (z, m))['levels'][0])) for z in (8, 9) for m in 'ABC']
print('Q1859, Q1860: vacuum, ring energy left and share of what all signs alike would give')
for m in 'ABC': print('  make %s:' % m, {z: (round(load('vacuum_%d%s' % (z, m))['left'], 4), round(load('vacuum_%d%s' % (z, m))['share'], 4)) for z in (4, 5, 6, 8, 9) if os.path.exists(os.path.join(OUT, 'vacuum_%d%s.json' % (z, m)))}, '; with six more lines %.4f (%.4f to %.4f)' % (np.mean(load('crowd_'+m)['left']), min(load('crowd_'+m)['left']), max(load('crowd_'+m)['left'])))
print('Q1861: how firm'); [print('  make %s: %.2f mean ties won, %.0f to %.0f J, %.0f to %.0f times 903 J; by the lower ring energy %.0f to %.0f times' % (m, load('firm_'+m)['gain'], *load('firm_'+m)['joules'], *load('firm_'+m)['times'], *load('firm_'+m)['times_lower'])) for m in 'ABC']
print('Q1862: half of the ring energy gone at a spread of', {m: round(load('even_'+m)['half'], 3) for m in 'ABC'}, 'of a bare ring move')
print('\nQ1863, Q1864: how many states of two electrons lie under 0.8 of one electron\'s next level'); C = {}
for f in glob.glob(os.path.join(OUT, 'count_*.json')):
    m = re.search(r'count_(\d)([ABC])_(\d*)_\d+', f); C.setdefault((m[1], m[2], m[3] or '0'), []).extend(json.load(open(f)))
near = lambda x, y: abs(x-y) < 1e-6
for (z, m, o), R in sorted(C.items()):
    if o != '0': continue
    w = (3, 1) if m == 'C' else (1, 3); print('  %s voxels, make %s: %d with one and three (C: three and one) in %d of %d cases, both signs of the steps' % (z, m, len({r['draw'] for r in R}), sum(r['as_is_count'] == w[0] and r['extra_count'] == w[1] for r in R), len(R)), end='')
    print('' if m == 'C' else '; spin nought as it is in %d, spin one with the extra minus in %d' % (sum(near(r['as_is_spin'], 0) for r in R), sum(near(r['extra_spin'], 2) for r in R)))
print('Q1865: least ring energy left between plain and turned', {z: '%.4f at %s' % min((v, k) for k, v in load('turn_%d' % z).items()) for z in (5, 6)})
print('Q1866: in a crowd on four voxels'); [print('  make %s, %s more lit walls at each voxel, %d draws: spin nought as it is in %d, spin one with the extra minus in %d, both in %d' % (m, o, len(R), sum(near(r['as_is_spin'], 0) for r in R), sum(near(r['extra_spin'], 2) for r in R),
    sum(near(r['as_is_spin'], 0) and near(r['extra_spin'], 2) for r in R))) for (z, m, o), R in sorted(C.items()) if o != '0']
more = [x for f in sorted(glob.glob(os.path.join(OUT, 'more_*.json'))) for x in json.load(open(f))]; print('no line fixed, and what decides: with an extra minus all spins alike have to lie lowest if ends exclude')
for m, name in (('X', 'ends that really exclude'), ('A', 'make A'), ('B', 'make B')): print('  %s:' % name, {n: '%d of %d, at most %.2f ring moves above' % (sum(x['extra minus'] < 1e-6 for x in r), len(r), max(abs(x['extra minus']) for x in r)) for n in (2, 3, 4) for r in [[x for x in more if x['make'] == m and x['electrons'] == n]]})
print('Q1867: one electron on the move, share of what all signs alike would give, by strength and sign of the steps', {z: {k: round(v[2], 3) for k, v in load('walk_%d' % z).items()} for z in (5, 6, 8)})
print('no line fixed: the trade in a crowded voxel, see crowd_table.txt; other pulls:'); [print('  '+open(f).read().strip()) for f in sorted(glob.glob(os.path.join(OUT, 'pulls_*.txt')))]
print('no line fixed: three lit walls, a dark voxel, lines with a direction:'); [print('  '+l) for f in ['three', 'dark', 'dark_crowd', 'order']+sorted(os.path.basename(g)[:-5] for g in glob.glob(os.path.join(OUT, 'arrows_*.json'))) for l in open(os.path.join(OUT, f+'.txt')).read().strip().split('\n')]
