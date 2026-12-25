"""Fills qc_note_template.txt from the saved output in out/ and writes the correction note. Run as: python3 qc_mknote.py HH:MMZ
Before it writes, it checks that every phrase set in quotes in the left column of a table is really in one of the notes that are corrected (as they stood at commit e8aadf9)."""
import glob, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(H, '..', '..'))
NAME = '2026-12-25_what-an-independent-check-corrects-in-four-steps-on-an-electron-and-a-quark-as-one-kind-of-thing-and-on-what-fills-the-vacuum_note.md'
BEFORE = 'e8aadf9'
J = lambda n: json.load(open(os.path.join(H, 'out', n + '.json')))


def power(x, n=2):
    m, e = f'{x:.{n - 1}e}'.split('e')
    return m + r'\times10^{' + str(int(e)) + '}'


# ---- where the charge sits (section 2) ----
h = J('half'); had = h['hadrons to one muon pair']; free = h["part on the left half's point if it is left free, from the 14 leans"]; pairs = h['pairs with one twist']; ties = h['over the ties']
sq, push, nu = h['squeezed electrons, per cubic meter'], h["left half's push on itself over the right half's, 5e-28 m"], h["neutrino's part on the point, units"]
same = h['two nets with a tie against light and the Z, largest difference at LEP2']
assert same < 1e-14 and had['measured'][0] - had['count if right quarks showed a sixth on the point too'] > 18 * had['measured'][1] and free['scatter for a whole unit on the point and no Z'] > 3000
assert pairs['at rest'] == pairs['once round each other, left out of the list and not said so'] == 16 and pairs['their spins'] == ['1/2', '3/2']
left, right = ties['left half of an electron'], ties['right half']
assert abs(right['units'] - left['units'] - .5) < 1e-12 and max(left["largest miss against one length, the Z's"], right["largest miss against one length, the Z's"]) < 1e-9
assert f'{ties["the Z\'s length, m"]:.3g}' == '2.16e-18' and f'{ties["the W\'s, m"]:.3g}' == '2.46e-18' and abs(push['with all three turns of the label'] - 1.6) < .05
nus = [nu[f'mean of 2013, mixing {x}'][0] for x in ('0.2231', '0.2315', '0.2386')]; more = [nu[f'mean of 2024, mixing {x}'][0] - n for x, n in zip(('0.2231', '0.2315', '0.2386'), nus)]
assert len({f'{x:.3f}' for x in more} - {'0.005', '0.006'}) == 0 and abs(sq['at the pion\'s weight, electrons alone'] / 1.2e43 - 1) < .01
V = dict(CLOCK=sys.argv[1], rq=f"{100 * had['part made with right quarks']:.0f}", had=f"{had['count, right quarks with 2/3 and -1/3 on the point']:.2f}", six=f"{had['count if right quarks showed a sixth on the point too']:.2f}",
         sixerr=f"{had['out by, errors']:.0f}", same='15 digits', narrow=f"{h['the right half\'s cloud in the four-strand picture, m, and 5e-28 m over it'][1]:.0f}", round=16, tieL=f"{-left['units']:.2f}", tieR=f"{right['units']:.2f}",
         nu1=f'{nus[0]:.2f}', nu2=f'{nus[1]:.2f}', nu3=f'{nus[2]:.2f}', nu4=f'{sum(more) / 3:.3f}', mu='$' + power(sq['muons come in at']) + '$', both='$' + power(sq["at the pion's weight, electrons and muons"]) + '$',
         self=f"{push['with the two nets of this step']:.2f}", x=f"{free['units'][0]:.3f}", dx=f"{free['units'][1]:.3f}")

# ---- the coat that voxels make (section 3) ----
latch, rings, simple, still, idle, slow = J('latch'), J('rings'), J('simple'), J('still'), J('idle'), J('slow')
best, rest, endless = rings['level at p = 0.5, per voxel: best pattern, rings at rest, endless net by averages']
assert rings["the block's best pattern"]['six-rings with half a turn, share'] == 1 and rings['rings at rest']['six-rings with half a turn, share'] == 0
assert (idle['4 voxels']['each comes at least'], idle['6 voxels']['each comes at least']) == (2, 4)
at = next(r for r in simple['exactly, 8 voxels, common wave between voxels that do not touch'] if r['p'] == .4)
none = lambda k: {r['p']: r['lowest'].endswith('no coat') for r in J(f'ports_{k}')['rows']}; paired = lambda k: [r['p'] for r in J(f'ports_{k}')['rows'] if r['lowest'] == 'pairs off through one port, no coat']
assert all(all(none(k).values()) for k in (7, 8)) and min(paired(5)) == min(paired(6)) == 3 and not any(paired(k) for k in (1, 2, 3)) and len(none(8)) == 13 and (min(none(8)), max(none(8))) == (.25, 8)
quiet = {(v, n): J(f'quiet_{v}_{n}') for v, n in ((8, 1), (10, 1), (12, 1), (14, 1), (8, 2), (10, 2), (12, 2), (14, 2), (8, 3), (10, 3))}
exact = lambda v, n: quiet[v, n]['common wave between voxels that do not touch'] / quiet[v, 1]['common wave between voxels that do not touch']; mean = lambda v, n: quiet[v, n]['by averages on the same block, its best rings'] / quiet[v, 1]['by averages on the same block, its best rings']
assert all(exact(v, n) > mean(v, n) for v, n in quiet if n > 1) and exact(8, 2) > exact(10, 2) > exact(12, 2) > exact(14, 2) and exact(8, 3) > exact(10, 3)
low, alike = 'ports free to differ, p = 1000 t', 'rings at rest, ports alike'; end = lambda n, how: still[f'{n} kinds'][how]['coat'] / still['1 kinds'][how]['coat']
assert all(still[f'{n} kinds'][low]['level per contact'] < still[f'{n} kinds'][alike]['level per contact'] for n in (1, 2, 3, 4))
sci0 = lambda x: '$' + power(x) + '$'
faint = J('faint'); assert 0 < max(r['coat'] for r in faint['7 kinds']) < 1e-3 and max(r['coat'] for r in faint['8 kinds']) == 0
V.update(com=f"{latch['the count is the latch: a ring of four and a plain crossing, order matters by']:.1f}", com0=sci0(latch['the same with a crossing that turns']), own=f"{latch['p = 0.37']['lowest level, the count is the latch']:.2f}", mine=f"{latch['p = 0.37']['lowest level, a latch of its own']:.2f}",
         ringB=f"{rings['the block\'s best pattern']['level of one turning kind on the endless net, per voxel, t']:.3f}", ringR=f"{rings['rings at rest']['level of one turning kind on the endless net, per voxel, t']:.3f}",
         onB=f"{rings['averages on the block of 16 set in at, best']:.2f}", onR=f"{rings['averages on the block of 16 set in at, at rest']:.2f}", sgn=f'{at["loads times the other kind\'s odd-or-even"]:.2f}', pln=f"{at['plain loads']:.2f}",
         endE=f'{endless:.2f}', blkB=f'{best:.2f}', blkR=f'{rest:.2f}', pcB=f'{100 * (best / endless - 1):.0f}', pcR=f'{100 * (rest / endless - 1):.0f}', win4=f'{min(paired(4)):g}',
         slow=slow['slow waves'], taken={9: 'nine'}[slow['taken up by carriers']], rest={6: 'six'}[slow['left over']], a2=f'{end(2, low):.2f}', a3=f'{end(3, low):.2f}', a2even=f'{end(2, alike):.2f}',
         gain=f"{100 * (still['2 kinds'][low]['level per contact'] / still['2 kinds'][alike]['level per contact'] - 1):.0f}", big1=f"{quiet[14, 2]['states'] / 1e6:.0f}", big2=f"{quiet[10, 3]['states'] / 1e6:.0f}",
         **{f'e{n}_{v}': f'{exact(v, n):.2f}' for v, n in quiet if n > 1}, **{f'a{n}_{v}': f'{mean(v, n):.2f}' for v, n in quiet if n > 1})
assert set(slow['where the left ones sit']) == {f'strand {i}, label down, charge -0.333' for i in (1, 2, 3)}

# ---- one line on four strands, and the ground (sections 4 and 5) ----
w, m, like, pulls, plain, turn = J('waves'), J('media'), J('like'), J('pulls'), J('plain'), J('turn')
note, ways = m['the 400 media of the result note'], [v for k, v in m.items() if 'one strand, one label, of 100' in v]; first = ways[0]; key = 'one strand, one label among those with a floor, of 100, by a push common to all pairs'
span = [x for y in ways for x in (y['one strand, one label, of 100'], *y[key].values())]; hands = m['both hands, the 360 media of the note']; circuits = w["ground on one terminal, tie between the hands on one strand, all 21 carriers kept"]
assert abs(w["part of light that is the left label's"] - 3 / 8) < 1e-12 and w['of them, set by set'] == [8, 3, 1] and w['with the tie'] == 9 and sum(circuits.values()) == w['such circuits'] == 256 and len(ways) == 4 and like['largest difference'] < 1e-15
assert [round(x, 3) for x in like['like pairs as an average of four other orders'].values()] == [.2, .1, .5, .2] and turn['one end for each strand']['electron and neutrino alone'] == '-1/2' and turn['one end for each strand']['all four'] == '0'
far = pulls['in units of hbar c over a']; answer = like['loads answer this many times as strongly as pairs']; one = 'like pairs first, of 100'; third = "an end with a mirrored end of the same hand, strands and labels even"
V.update(by={12: 'Twelve'}[w['let by by the filling alone']].lower(), mix='three eighths', few=f"{max(y[key]['0'] for y in ways[1:]):.0f}", nofloor=400 - note['least energy above nought (a floor to fourth order)'], floor=note['least energy above nought (a floor to fourth order)'], floor1=note['of these: one strand, one label'],
         f0=f"{first[key]['0']:.0f}", f1=f"{first[key]['1']:.0f}", f2=f"{first[key]['2']:.0f}", f5=f"{first[key]['5']:.0f}", all=f"{first['one strand, one label, of 100']:.0f}", even=f"{first['even on all four strands, neither label ahead, of 100']:.0f}", evenf=f"{first['the same among those with a floor']:.0f}",
         **dict(zip(('ways1', 'ways2', 'ways3'), (f'{x:.0f}' for x in sorted(y['one strand, one label, of 100'] for y in ways[1:])))), LOW=f'{min(span):.0f}', HIGH=f'{max(span):.0f}', hf=hands['of these on one hand'], hfl=hands['with a floor'],
         l5=f'{answer["0.5"][one]:.1f}', l3=f'{answer["0.3"][one]:.0f}', l0=f'{answer["0"][one]:.0f}', nt=f"{like['without twins, saved: like pairs first, of 100']:.1f}", volts=w['voltage settings'], same9=circuits["tie on the ground's strand: 9 left, [8, 1]"], other5=circuits['tie on another strand: 5 left, [3, 1, 1]'],
         pull=f'${far[third]:.3f}$', weak=f"{pulls['too weak by'][third]:.1f}", pl=f"{plain['ends whose half unit is taken up']['one strand, one label, one hand']:.0f}", pr=f"{plain['pairs']['one strand, one label, one hand']:.0f}", lib=m['fresh media']['media'])

text = open(os.path.join(H, 'qc_note_template.txt')).read()
for k, v in V.items():
    assert '{' + k + '}' in text, k
    text = text.replace('{' + k + '}', str(v))
assert not re.search(r'\{[A-Za-z]\w*\}', re.sub(r'\$[^$]*\$', '', text)) and '\u2014' not in text and '\u2192' not in text

# ---- the quotes ----
flat = lambda s: re.sub(r'\s+', ' ', s.replace('*', '').replace('\u2019', "'")).lower(); old = []
for start in ('an-electron-and-a-quark-can-be-the-same-thing-', 'an-electrons-charge-is-a-voltage-above-', 'half-of-an-electrons-charge-sits-on-', 'voxels-can-make-the-vacuums-coat-'):
    old.append(glob.glob(os.path.join(R, f'2026-12-25_{start}*_result.md'))[0])
old = flat(' '.join(subprocess.run(['git', '-C', R, 'show', f'{BEFORE}:./{os.path.basename(f)}'], capture_output=True, text=True, check=True).stdout for f in old + ['2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md']))
quotes = [q for line in text.split('\n') if line.startswith('| ') for q in re.findall(r'"([^"]+)"', line.split(' | ')[0])]
missing = [q for q in quotes if flat(q).rstrip(',.') not in old]
assert not missing, missing
open(os.path.join(R, NAME), 'w').write(text)
print(NAME, len(text), 'characters;', len(quotes), 'quotes found')
