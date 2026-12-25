"""Fills ck_coat_template.txt from the saved output in ../stuff/out/ and writes the correction note on the steps about the vacuum's coat and its noise. Run as: python3 ck_coat_mknote.py HH:MMZ"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, '..', 'stuff', 'out')
NAME = '2026-12-25_what-an-independent-check-corrects-in-the-steps-on-the-vacuums-coat-and-on-its-noise_note.md'
a, g, x = (json.load(open(os.path.join(S, n + '.json'))) for n in ('audit', 'growth', 'voxel'))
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
V = dict(CLOCK=sys.argv[1], PAIRS='\n'.join(rows), HANDS='\n'.join(hands), TURN='\n'.join(turn), across5=sci(far['5e-28 m']), across35=sci(far['3.5e-29 m']), acrossP=sci(far['Planck length']), floor=f'{min(floor):.0f}', heavy=f'{min(heavy):.0f}', margin=f'{min(floor) - 125.13:.0f}',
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
print(NAME); print('\n'.join(rows + hands + turn)); print({k: v for k, v in V.items() if len(str(v)) < 40})
