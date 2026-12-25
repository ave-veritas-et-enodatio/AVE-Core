"""Fills ck_coat_template.txt from the saved output in ../stuff/out/, ../noise/out/ and ../gain/out/ and writes the correction note on the steps about the vacuum's coat, its noise and its ripple.
Run as: python3 ck_coat_mknote.py HH:MMZ, the clock time of the part on the ripple."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, '..', 'stuff', 'out')
NAME = '2026-12-25_what-an-independent-check-corrects-in-the-steps-on-the-vacuums-coat-and-on-its-noise_note.md'
a, g, x = (json.load(open(os.path.join(S, n + '.json'))) for n in ('audit', 'growth', 'voxel'))
z, zc = (json.load(open(os.path.join(H, '..', 'noise', 'out', n + '.json'))) for n in ('audit', 'magnet'))
WHERE = {'5e-28 m': r'$5\times10^{-28}$ m', '3.5e-29 m': r'$3.5\times10^{-29}$ m', 'Planck length': 'the Planck length'}


def sci(v, n=1):
    m, e = f'{v:.{n}e}'.split('e')
    return '$' + m + r'\times10^{' + str(int(e)) + '}$'


def pick(start):
    k = [n for n in a if n.startswith(start)]
    assert len(k) == 1, (start, k)
    return a[k[0]]


# pairs of unknown parts
p = pick('pairs of unknown parts'); rows, floor, heavy = [], [], []
for w, name in WHERE.items():
    d = p[w]; r = d['strands, GeV of the parts and of the ripple']; low, n = d['least of these']; big, m = d['least ripple with parts over 100.8 GeV']
    assert n == d['most strands before the weak push is boundless']                        # the ripple falls with every strand, so the least is at the most
    rows.append(f"| {name} | {d['as in the note, 80 strands'][1]:.1f} GeV | {r['80'][1]:.1f} | {r['120'][1]:.1f} | {n} | {low:.1f} | {big:.0f}, with {m} strands |"); floor.append(low); heavy.append(big)
wrote = min(p[w]['as in the note, 80 strands'][1] for w in WHERE); most = {w: p[w]['most strands before the weak push is boundless'] for w in WHERE}
many = {w: {int(n): v[1] for n, v in p[w]['strands, GeV of the parts and of the ripple'].items()} for w in WHERE}
assert many['5e-28 m'][90] > 140.13 > many['5e-28 m'][100] and round(wrote - 125.13) == 31 and most['5e-28 m'] == 35 and most['Planck length'] == 24

# pairs of the two hands on four ports
h = pick('pairs of the two hands'); net = {n: next(v for k, v in h.items() if k.startswith(n)) for n in ('even net', 'even, 48', 'even, 72', 'crowded, 32', 'crowded, 48', 'crowded, 64')}
above = lambda n, gap: 100 * (net[n][gap]['sharp ripple over twice the gap'] - 1); per = lambda v: f'{v:.1f}' if v < 9.5 else f'{v:.0f}'
peak = [k for k in net['even net']['-1.0'] if k.startswith('the loose pairs')][0]; hands = []
for gap in ('-1.0', '-0.3', '-0.1', '-0.03'):
    assert all(net[n][gap]['sharp ripple over twice the gap'] is None and net[n][gap]['lowest loose pair over twice the gap'] - 1 < 1e-4 for n in net if n.startswith('crowded'))
    q = [v for n in net if n.startswith('crowded') for v in net[n][gap][peak]]; lo, hi = f'{min(q):.1f}', f'{max(q):.1f}'
    hands.append(f"| {gap[1:].removesuffix('.0')} | {per(above('even net', gap))} per cent | {per(above('even, 48', gap))} | {per(above('even, 72', gap))} | none | {lo if lo == hi else lo + ' to ' + hi} |")

# one voxel, the turning, the conditions
f = pick('a thing of fixed length: cost'); assert all(abs(v[0] - v[2]) < 1e-9 and abs(v[1] - v[0]) < 1e-6 for v in f.values()) and round(f['1.6666666666666667'][0], 1) == 14.1
t = pick('turning over'); assert max(abs(v - 1) for v in t) < 3e-13
turn = [f'| {n} | 1 |' if abs(v - 1) < 1e-15 else f'| {n} | 1, to better than {k} part{"s" * (k > 1)} in $10^{{13}}$ |' for n, v, k in zip(('0.1', '1', '10', '30'), t, (0, 0, 1, 2))]
db, far, wide, top = pick('noise over level'), pick("the electron's own length"), pick('width at which'), pick('top quark that leaves')
trem, energy, both = pick("share of the coat's stiffness"), pick('energy that goes with'), pick('with it in place of 1')
grid, lift = pick('boundless self-push on a grid'), pick('if the difference is carried over')
c = g['5e-28 m']; push = c['self-push there']; one = [v for k, v in push.items() if k.count(',') == 0]
assert round(push['as measured'], 3) == -.004 and round(min(one), 3) == -.006 and round(max(one), 3) == .002
assert round(db['5e-28 m']) == 176 and [round(v) for v in c['pairs of top quarks: top quark and ripple, GeV']] == [245, 280]
assert round((top['5e-28 m'][2] - top['5e-28 m'][1]) / 2, 2) == .33 and round(top["10^14.5 GeV"][0] - top['Planck length'][0], 1) == .2
assert round(wide['bell curve in space and time'], -1) == 130 and round(both['5e-28 m'][0][0], 1) == 126.4 and round(both['5e-28 m'][0][1]) == 203 and round(both['5e-28 m'][0][2], 1) == 171.9
# the electron in the noise
en, own, at, nine = z['ends'], 'ends at the own wave number', 'half at', 'nine tenths at'; mu = "the muon's excess if light ends at the electron's own wave number"
hard, four, heavylight, bell = (en[n] for n in ('sharp, wave number', 'sharp, four-momentum', 'a heavy partner of light taken off', 'bell curve in four-momentum')); soft = [v for n, v in en.items() if n.startswith('soft')]; every = [hard, four, heavylight, bell, *soft]
assert len(soft) == 4 and en['four-momentum form against heavy light, largest difference'] < 1e-12 and all(v['right by chance if it ends at'] is None for v in (four, heavylight, bell)) and round(100 * (hard[own] - 1)) == 22 and round(100 * (1 - bell[own])) == 25 and abs(four[own] - (3 * 5 ** .5 - 5) / 2) < 1e-12
two = lambda q, f: f"{f % min(v[q] for v in soft)} to {f % max(v[q] for v in soft)}"; row = lambda name, v: f'| {name} | {v[own]:.2f} | {v[at]:.2f} | {v[nine]:.2g} |'
ENDS = [row('sharp edge in wave number, for an electron at rest (*mine*)', hard), f"| soft edge in wave number, four shapes | {two(own, '%.2f')} | {two(at, '%.2f')} | {two(nine, '%.2f')} |", row('sharp edge in wave number and rate together', four), row('a heavy partner of light taken off', heavylight), row('bell curve in wave number and rate together', bell)]
chance = [v['right by chance if it ends at'] for v in soft]; gev = en['1 part in 1e9, GeV']; coarse, deep, sp, ln, sh = (z[n] for n in ('coarse', 'deep', 'speeds', 'line', 'shares')); d5 = deep['5e-28 m']; pc = lambda v, n=2: f'{100 * v:.{n}f}'
assert round(gev['sharp, wave number'], 1) == 15.5 and abs(sp["slope of the excess in light's speed over the electron's"] + 7 / 3) < 1e-6 and all(abs(p - q) < 1e-4 for p, q in sp['slope band by band, nz_core and the separate working'].values())
assert [pc(v) for v in d5['smooth sum: inertia, moment']] == ['12.05', '-11.93'] and abs(d5['net: moment and inertia together'] - sum(d5['smooth sum: inertia, moment'])) < 1e-7 and round(100 * (d5['net']['rest'] - d5['smooth sum: inertia, moment'][0]) / 2, 1) == .7 and pc(deep['the same, first order']) == '0.04'
sea = [ln[n]["light's speed shifted by one electron's sea, per cent, at 10, 100 and 1,000 hops"][-1] for n in ('halves kept apart', 'links turn the halves')]; assert all(abs(p / q - 1) < 1e-3 for p, q in (ln[n]['magnetic side at 2 hops: small field, whole levels'] for n in ('halves kept apart', 'links turn the halves')))
assert [round(zc['speed'][n]['electron over light, less one'] * 100, 2) for n in ('keeps', 'turns')] == [-.94, -1.23] and round(ln['rings, four-port']['half a turn is so many times the root of that']) == 11 and [round(9 * sh['inertia'][n]) for n in ('steady', 'moving')] == [-2, 11] and [round(3 * sh['excess'][n]) for n in ('steady', 'moving')] == [-2, 5] and [round(3 * sh['rest'][n]) for n in ('steady', 'moving')] == [2, 1]
assert sh['moment in magnetons of the electron with its field: smallest band, largest band'][0] > 0 and .43 < min(v[nine] for v in every) < .44
hop = sh['weight added per factor e over 3 alpha/2 pi, between hops']; cut = lambda n: ln['rings, ' + n]['light slowed if the ring bends like a cosine, per cent']
N = dict(ENDS='\n'.join(ENDS), nlow=f'{min(v[nine] for v in every):.2f}', nhigh=f'{max(v[nine] for v in every):.1f}', speed=f"{1e10 * sp['1 part in 1e9 asks for speeds equal to']:.1f}", speed2=f"{1e10 * sp[next(n for n in sp if n.startswith('the same if light'))]:.1f}", untuned=f"{-100 * sp[next(n for n in sp if n.startswith('excess changed'))]:.1f}",
         inet=pc(d5['net']['inertia'], 1), mnet=pc(-d5['net']['moment'], 1), rnet=pc(d5['net']['rest']), inet2=pc(d5['net']['inertia']), mnet2='$' + pc(d5['net']['moment']) + '$', rsm=pc(d5['smooth sum: rest']), sum=pc(d5['net: moment and inertia together'], 3), c1=round(100 * (coarse['1 hops'] - 1)), c2=round(100 * (coarse['2 hops'] - 1)), c5=round(100 * (coarse['5 hops'] - 1)),
         chlow=f'{min(chance):.2f}', chhigh=f'{max(chance):.1f}', mulow=f'{100 * min(v[mu] for v in every):.1f}', muhigh=f'{100 * max(v[mu] for v in every):.1f}', gev2=f"{gev['a heavy partner of light taken off']:.0f}", gev3=f"{gev['sharp, four-momentum']:.2f}",
         sea0=f'{sea[0]:.2f}', sea1=f'{sea[1]:.2f}', all0=f'{8 * sea[0]:.1f}', all1=f'{8 * sea[1]:.1f}', cub=f"{cut('cubic'):.1f}", dia=f"{cut('four-port'):.1f}", h1=round(100 * (hop['10 and 20'] - 1)), h2=round(100 * (hop['5 and 10'] - 1)))
# how a weight answers when the coat ripples
r = json.load(open(os.path.join(H, '..', 'gain', 'out', 'audit.json'))); rw = json.load(open(os.path.join(H, '..', 'gain', 'out', 'walls.json')))['kinds']; rs, w95, w5 = r['signs'], '95 in 100', 'five'; num = lambda v, n: ('$' + f'{v:.{n}f}' + '$') if v < 0 else f'{v:.{n}f}'
span = lambda w, n=3, both=', and ': both.join(f'{num(a, n)} to {num(b, n)}' for a, b in w); own = lambda w: span(w, 2); way, fig = 'a gain of -1 is off by, uncertainties', r['windows']; first, light_b, late = (fig[n] for n in ('roots of the rates, bottom quark at 4.18 GeV', 'roots of the rates, at 2.8 GeV', 'ATLAS 2026, bottom quark at 4.18 GeV')); thick = fig["the layer's thickness"]
assert [len(d[w5][k]) for d, k in ((first, 'together'), (light_b, 'together'), (late, 'together'), (first, 'each by itself'), (thick, 'together'))] == [1, 2, 2, 2, 2] and all(len(d[w95][k]) == 1 for d, k in ((first, 'together'), (light_b, 'together'), (late, 'together'), (first, 'each by itself'), (thick, 'together')))
assert 2.4 < (first[w5]['together'][0][1] - first[w5]['together'][0][0]) / (first[w95]['together'][0][1] - first[w95]['together'][0][0]) < 2.7 and max(abs(v) for v in first[w95]['together'][0]) < .04 < min(abs(v) for v in first[w5]['together'][0]) and all(min(abs(abs(rw['tau'][k]['gain if the coat makes it']) - .954) / .12, abs(abs(rw['muon'][k]['gain if the coat makes it']) - 1.1446) / .25) > 23 for k in ('layer', 'depths', 'sides'))
back, tw, fl = first['next best place']['gains there'], rs['two coats, the lower one falls'], rs['share that falls as the square by itself']; two_ = rs['one coat, two roads, links of strength one']; ch = r['chain']; stores = [v['stores too']['two flashes over the expected'] for v in ch.values()]; steps = [v['steps too']['two flashes over the expected'] for v in ch.values()]; q = r['quick']; rl, lay, siz = r['light'], r['layer'], r["sizes with the bottom quark's width put back"]
assert abs(two_['gains, heavy and heavy and tau'][2] + 1) < .03 and abs(two_['heavy ones added up']) < .03 and abs(r['twins']['up kinds +2/3, down kinds -8/3'] - 1) < 1e-9 and round(r['twins']['down kinds only'], 1) == 1.3 and min(v['tau off by, uncertainties'] for v in lay.values()) > 16 and round(q["the plain wall's own swing"]) == 108 and round(q['a voxel at 5e-28 m'] / 1e11) == 4 and round(q['voxel at 5e-28 m over the first'] / 1e8) == 5 and round(rl["at the ripple's rate, W and top"]) == 75
assert all(abs(v - 1.10) / .06 > 5 for v in stores) and round(rl['slowly, all charged weights']) == -43
R = {'u' + k[0]: f"{v:.1f}" for k, v in rs[way]['roots of the rates'].items()} | {'v' + k[0]: f"{v:.1f}" for k, v in rs[way]['ATLAS 2026'].items()} | {'s' + k[0]: num(v, 1) for k, v in back.items()} | {'r' + k[0]: f'{v:.2f}' for k, v in siz.items()} | {k + l: span(d[n]['together']) for k, d in (('q', first), ('b', light_b), ('a', late), ('t', thick)) for l, n in (('95', w95), ('5', w5))} | {k + l: v for l, n in (('95', w95), ('5', w5)) for k, v in (('e', span(first[n]['each by itself'])), ('x', own(first[n]['electron, together'])), ('y', own(thick[n]['electron'])))}
R |= dict(low95=f"{tw['the lower coat' + chr(39) + 's level at most, GeV'][w95]:.0f}", low5=f"{tw['the lower coat' + chr(39) + 's level at most, GeV'][w5]:.0f}", road=f"{two_['partners at, GeV'] / 1000:.1f}", flash=f"{fl['two flashes of light over the expected with one such charged partner']:.2f}", glue=f"{fl['seen as often with one such quark partner']:.1f}", w1=round(q['from the measured size, one']), w95=round(q[w95]), w5=round(q[w5]),
          two=f"{r['break: the muon and a gain of 2, 3, 4'][0]:.1f}", f1=f'{stores[0]:.2f}', f2=f'{stores[1]:.2f}', f3=f'{stores[2]:.1f}', h1x=f'{min(steps):.2f}', h2x=f'{max(steps):.2f}', slow=round(rl['slowly, W and top']), all=round(-rl['slowly, all charged weights']), c3=f"{lay['0.001']['tau']:.1f}", c4=f"{lay['0.0001']['tau']:.1f}")
V = dict(N, **R, CLOCK=sys.argv[1], PAIRS='\n'.join(rows), HANDS='\n'.join(hands), TURN='\n'.join(turn), across5=sci(far['5e-28 m']), across35=sci(far['3.5e-29 m']), acrossP=sci(far['Planck length']), floor=f'{min(floor):.0f}', heavy=f'{min(heavy):.0f}', margin=f'{min(floor) - 125.13:.0f}',
         db35=f"{db['3.5e-29 m']:.0f}", dbP=f"{db['Planck length']:.0f}", pulllow=f"{p[next(k for k in p if k.startswith('the top'))][0]:.3f}", pullpub=f"{p[next(k for k in p if k.startswith('the top'))][1]:.3f}", most35=most['3.5e-29 m'],
         same=f"{f['1.0'][0]:.1f}", samering=f"{pick('a thing of fixed length with equal costs'):.0f}", slope=f"{pick('the coat' + chr(39) + 's self-push and the cost'):.1f}", rmax=f"{100 * pick('fixed length: the second unit may cost'):.2f} per cent",
         shift=f"{pick('what one unknown thing')['203.3 GeV to 125']:.2f}", box4=f"{wide['plain box in space and time, side']:.0f}", box3=f"{wide['plain box in space at one moment, side']:.0f}", land=f"{100 * trem['5e-28 m'][1]:.0f}", feyn=f"{100 * trem['5e-28 m'][2]:.0f}",
         as01=f"{top['how well the strong push has to be known for 0.1 GeV']:.5f}", net=f'{energy:.1f}', lin=f"{both['5e-28 m'][1][0]:.1f}", stiff=f"{both['5e-28 m'][1][1]:.0f}", topnet=f"{both['5e-28 m'][1][2]:.1f}", gridmine=f"{grid['ripple']:.0f} GeV", lift=f'{lift[0]:.0f}', liftnet=f'{lift[1]:.0f}')
text = open(os.path.join(H, 'ck_coat_template.txt')).read()
used = set(re.findall(r'@(\w+)@', text)); assert used == set(V), (used ^ set(V))
for k, v in V.items():
    text = text.replace('@' + k + '@', str(v))
assert '@' not in text.replace('`main` @ ', '')
open(os.path.abspath(os.path.join(H, '..', '..', NAME)), 'w').write(text)
print(NAME); print('\n'.join(rows + hands + turn + ENDS)); print({k: v for k, v in V.items() if len(str(v)) < 40})
