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

# the second half: linked flux tubes (section 3) and the two halves (section 4)
q = J('halves')
links = [r for n in ('links_order', 'links_table', 'links_large_10_5_3_first', 'links_large_12_6_3_first', 'links_large_12_6_3_together', 'links_large_12_6_0.8_first') for r in J(n)]
other = J('links_constant') + J('links_large_10_5_3_together_m0.4')
for r in links + other:                                                         # whole numbers, one link at the end, and a net that no wave can tell from the empty one
    assert abs(abs(r['electrons_changed']) - round(abs(r['electrons_changed']))) < 1e-6 and r['largest_step'] < .2 + 1e-9 and r['ends_empty'] < 1e-12 and abs(abs(r['link_at_the_end']) - 1) < 1e-9
assert all(r['constant'] == 1 for r in links)
stay = lambda r: round(abs(r['electrons_changed']))
wide = lambda r: f"{(2 * r['start_width'])**.5:.1f}"                              # the slips are spread as heat spreads: root of twice the width, in voxels
part = lambda r: f"{abs(r['link_in_the_flux_at_half_a_fluxoid']):.2f}"
way = {'together': 'both together', 'first': 'the one first', 'second': 'the other first'}
rows3 = []
for size in sorted({(r['voxels'], r['side']) for r in links}):
    for order in way:
        for n in (0, 1):
            g = [r for r in links if (r['voxels'], r['side'], r['order'], stay(r)) == (*size, order, n)]
            if g:
                rows3.append(f"| {size[0]}, {size[1]} | {way[order]} | {span([wide(r) for r in g])} | {span([part(r) for r in g])} | {n} |")
switch = lambda order: (max(part(r) for r in links if r['side'] == 4 and r['order'] == order and not stay(r)), min(part(r) for r in links if r['side'] == 4 and r['order'] == order and stay(r)))
const = lambda side, n: sorted(r['constant'] for r in other + links if r['side'] == side and r['order'] == 'together' and stay(r) == n)
assert max(const(3, 0)) < min(const(3, 1)) and max(const(4, 0)) < min(const(4, 1)) and not const(5, 0)
sl = J('links_slips')
assert all(abs(r['electrons_changed']) < 1e-9 and r['end_differs_from_the_two_squares_by'] == 0 for r in sl)
lane = json.load(open(os.path.join(H, '..', 'links', 'out', 'lane.json')))['tube']
at = lambda k: max(sorted(lane['right'][min(range(len(lane['k'])), key=lambda i: abs(lane['k'][i] - k))], key=abs)[:3])      # the next wave above the middle, beside the lane itself
coat, coats = json.load(open(os.path.join(H, '..', 'links', 'out', 'coat.json')))['coats'], J('links_coats')
assert coats['coats'] == coats['gentle']['drawn'] + coats['steep']['drawn'] == 300 and coats['gentle']['fail'] == 0 and coat['tried'] - coat['too_steep'] == 100
sh, one, x = q['shares'], {r['free_angle_over_pi']: 100 * r['off_at_most'] for r in q['one_per_cent']}, q['doubles']
assert sh['rule_off_at_most'] < 1e-4 and max(one[.25], one[.5], one[.75]) < 1 and x['every_level_has_one_half_a_turn_higher_off_at_most'] < 1e-14
assert all(abs(r['rest_rate_over_miss'] - 1) < 1e-9 for r in q['coil']['rows']) and all(sorted(round(v / r['miss']) for v in r['levels_at_rest']) == [-1, 1, 1, 1] for r in q['coil']['plain_wave_with_a_fixed_miss'])
assert {(r['places'], r['waves_at_each']) for r in x['at_the_zone_faces']} == {(4, 4.)} and q['push']['cost_with_one_turn_of_levels_only'] == 0
FINE, MISS = 3.5e-29, 9.1093837e-31 * 299792458 / 1.054571817e-34 / 3                # section 9Z's estimate for four ports, m; the electron's turns per meter over three, since a contact runs three times as fast as a half
V.update(LINKS='\n'.join(rows3), lo1=switch('first')[0], hi1=switch('first')[1], lo2=switch('second')[0], hi2=switch('second')[1],
         m3=min(const(3, 1)), m3no=max(const(3, 0)), m4=min(const(4, 1)), m4no=max(const(4, 0)), m5=min(const(5, 1)), slips=f"{sl[0]['slips']} slips on {sl[0]['voxels']} voxels a side, in {'three' if len(sl) == 3 else len(sl)} orders drawn by chance",
         p0=f"{100 * sh['best_pair']['least']:.0f}", p1=f"{100 * sh['best_pair']['mean']:.0f}", p2=f"{100 * sh['best_pair']['most']:.0f}", two=f"{100 * sh['directions_with_two_ports_behind']:.0f}",
         double=sci(x['half_a_turn_a_hop_in_electron_rest_rates']), places='four', a1=f"{one[.1]:.1f}", a05=f"{one[.05]:.1f}", tank=f"{100 * max(1 - r['rest_rate_over_formula'] for r in q['tanks']):.1f}",
         pion=f"{100 * q['pion']['off']:.1f}", pionl=f"{100 * q['pion']['off_with_lights_part']:.1f}", nx1=f"{at(.1):.2f}", nx2=f"{at(-.1):.2f}",
         mu=sci(MISS * FINE, 0), mu0=sci(MISS * 5e-28, 0), reach=sci(2.5e-18 / FINE, 0), reach0=sci(2.5e-18 / 5e-28, 0),
         tried=coat['tried'], steep=coat['too_steep'], drawn=coats['coats'], gentle=coats['gentle']['drawn'], hard=coats['steep']['drawn'], fail=coats['steep']['fail'])
text = open(os.path.join(H, 'ck_note_template.txt')).read()
for k, v in V.items():
    assert '{' + k + '}' in text, k
    text = text.replace('{' + k + '}', str(v))
assert not re.search(r'\{[A-Za-z]\w*\}', re.sub(r'\$[^$]*\$', '', text)) and '\u2014' not in text and '\u2192' not in text
open(os.path.join(R, NAME), 'w').write(text)
print(NAME, len(text))
