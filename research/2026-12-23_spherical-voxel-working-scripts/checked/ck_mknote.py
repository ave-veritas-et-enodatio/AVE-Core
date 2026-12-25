"""Fills ck_note_template.txt from the saved output in out/ and writes the correction note. Run as: python3 ck_mknote.py HH:MMZ"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(H, '..', '..'))
NAME = '2026-12-25_what-an-independent-check-corrects-in-the-four-steps-on-what-an-electron-is_note.md'
J = lambda n: json.load(open(os.path.join(H, 'out', n + '.json')))
s8, s6, c = J('spread_8'), J('spread_6'), J('small')


def sci(x, n=1):
    m, e = f'{x:.{n}e}'.split('e')
    return '$' + m + r'\times10^{' + str(int(e)) + '}$'


def span(x):
    x = sorted(set(x))
    return str(x[0]) if len(x) == 1 else f'{x[0]} to {x[-1]}'


assert s8['states'] == 1024 and s8['rest']['within_a_quarter'] == 0
rows = [f"| nothing: all alike | {s8['rest']['lowest']:.2f} | 0 |"]
for k, name in (('0.5', 'half a radian'), ('1', '1 radian'), ('1.5', '1.5 radians'), ('any', 'any turn at all')):
    r = s8['rough'][k]
    low = sorted(x['lowest'] for x in r)
    rows.append(f"| {name} | {'under 0.001' if low[-1] < 1e-3 else span([f'{x:.2f}' for x in low])} | {span([x['within_a_quarter'] for x in r])} |")
assert max(x['label_on_the_voxel_changes_by'] for r in s8['rough'].values() for x in r) < 5e-14
note, sharp = s8['round']['as in the note'], s8['round']['sharp']
assert (note['start']['below'], note['end']['below'], sharp['start']['below'], sharp['end']['below'], sharp['start']['within_a_quarter']) == (512, 514, 512, 512, 0)
h8, h = c['soft hand']['8 voxels a side'], c['soft hand']['endless net']
t, r, z, p = c['twins in step, GeV'], c['rings'], c['Z'], c['partners']
assert p['of these all alike'] == [[2, 2, 2]] and round(z['ratio'], 2) == round(z['ratio_from_the_asymmetry'], 2) == .86
assert round(1 - r['as saved, 6 voxels, node 2']['least_cost'] / r['as saved, 4 voxels, node 2']['least_cost'], 2) == .23
assert abs(r['as saved, 4 voxels, node 2']['least_cost'] - 1.55) < .006 and abs(r['as saved, 6 voxels, node 2']['least_cost'] - 1.19) < .006
assert all(abs(r[f'as described, {n} voxels, node 4']['least_cost'] / r[f'as saved, {n} voxels, node 4']['least_cost'] - 1) < .02 for n in (4, 6))
w = c['widest spacing, m']
assert f"{w['section 9HB, 0.13 GeV^2']:.1e}" == '5.4e-32' and f"{w['section 9DD, 0.11 GeV^2']:.1e}" == '5.9e-32'
V = dict(CLOCK=sys.argv[1], ROUGH='\n'.join(rows), Z=f"{100 * z['ratio']:.0f}", Zm=f"{100 * z['ratio_from_the_asymmetry']:.0f}", soft8=f"{100 * h8['share_with_a_hand_under_one_half']:.0f}", softall=f"{100 * h['share_with_a_hand_under_one_half']:.0f}",
         pull8=f"{h8['pull_on_right_over_left_by_squares']:.2f}", pullall=f"{h['pull_on_right_over_left_by_squares']:.2f}", sharp=sharp['end']['within_a_quarter'],
         **{f't{n}': f"{t[f'one family, cut at {n} times their weight']:.0f}" for n in (2, 3, 5)}, sets=p['sets of three in twelfths'], r4=f"{r['as described, 4 voxels, node 2']['least_cost']:.2f}", r6=f"{r['as described, 6 voxels, node 2']['least_cost']:.2f}",
         s3=sci(w['0.13 GeV^2 with the growth on the way out']), nu=f"{c['sheets of the coat']['more for the neutrino']:.0f}", rough6=span([x['within_a_quarter'] for x in s6['rough']['any']]))
text = open(os.path.join(H, 'ck_note_template.txt')).read()
for k, v in V.items():
    assert '{' + k + '}' in text, k
    text = text.replace('{' + k + '}', str(v))
assert not re.search(r'\{[A-Za-z]\w*\}', re.sub(r'\$[^$]*\$', '', text)) and '\u2014' not in text and '\u2192' not in text
open(os.path.join(R, NAME), 'w').write(text)
print(NAME, len(text))
