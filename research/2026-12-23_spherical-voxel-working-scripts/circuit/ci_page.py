"""Builds the page 'The vacuum's ideal circuit' from ci_page.src.html, the drawings of ci_draw.py and the numbers in out/*.json, and checks every number that is
typed into the page's text against those files. Usage: ci_page.py <where to write index.html>"""
import json
import re
import sys
from pathlib import Path
import ci_draw
import ci_foam
import ci_holders
sys.path.insert(0, str(Path(__file__).parent.parent / 'version2'))
import v2_draw
import v2_control_draw

HERE = Path(__file__).parent
UPDATED = 'Brought up to date on 25 December 2026.'
J = {n: json.loads((HERE / 'out' / f'{n}.json').read_text()) for n in ('light', 'tank', 'electron', 'box', 'rest', 'check', 'pace')}
rest, parts, pace = J['rest'], J['rest']['parts'], J['pace']['at_35e_30_m']
parts['highest_light_Hz'] = pace['highest_light_Hz']                         # 3.735 PeV; out/rest.json still has the 2.48 PeV of the fixed line Q1911
TRIM = J['pace']['largest_spacing_m']['best trim, every direction']
foamcell = HERE.parent / 'foamcell' / 'out'
F = json.loads((foamcell / 'verdicts.json').read_text())
foam, more = F['lines'], F['extra']
D, C, HOP = 3.5e-29, 299792458.0, 299792458.0 / 3.5e-29 / 6.283185307179586   # spacing, light's speed, c/d as a frequency
UP = str.maketrans('0123456789-', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻')
DOWN = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789−')


def sci(v, n=2):
    m, e = f'{v:.{n-1}e}'.split('e')
    return f'{m} × 10{str(int(e)).translate(UP)}'


def man(v, power, n=2):
    """v as so many times ten to a power that the page types itself; n figures"""
    q = v / 10.0 ** power
    assert .1 < abs(q) < 1000, (v, power)
    return f'{float(f"{q:.{n-1}e}"):.{max(0, n - 1 - int(__import__("math").floor(__import__("math").log10(abs(q)))))}f}'


def raised(s):
    """raised figures as marked-up text, and no line break between a figure and what belongs to it"""
    s = re.sub(r'(?<=\d) × (?=10)', '\u00a0×\u00a0', s)
    s = re.sub(r'(?<=[\d⁰¹²³⁴⁵⁶⁷⁸⁹]) (?=(Hz|GHz|V/m|m|dB|dBm/Hz|Ω|H|F|K|eV|keV|MeV|GeV|T|s|A|fs|J/m³)\b|Ω)', '\u00a0', s)
    return re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+', lambda m: f'<sup>{m[0].translate(DOWN)}</sup>', s)


light1 = [r for r in J['box']['Q1908']['light']['rows'] if r[1] == 1.3]
fill = {
    'D': sci(D), 'ILAS': sci(parts['strongest_light']['V_per_m']), 'CLAS': man(parts['strongest_light']['capacitance_up'], -10),
    'CES': man(rest['Q1910']['capacitance_up']['1.0'], -4), 'HALF': man(.5 * HOP, 35),
    'EPD': f"{max(J['box']['Q1908'][q]['worst'] for q in ('light', 'electron')) / 1e-11:.0f}",
    'CC': man(parts['contact_capacitor_F'], -40, 3), 'LR': man(parts['ring_coil_H'], -34, 3), 'PLS': man(rest['Q1911']['pulse_1_per_cent_Hz'][0], 35),
    'FHI': man(parts['highest_light_Hz'], 29), 'TIM': sci(rest['Q1911']['spacing_allowed_m'][0]), 'LG': man(parts['coil_to_ground_on_a_contact_at_least_H'], 44, 1),
    'FLO': man(parts['floor_of_light_at_most_Hz'], -4), 'LT': f"{J['tank']['Q1916']['h/2e^2']['for_one_voxel']['L_tie']:.2f}",
    'EPC': man(.27 * HOP, 35), 'HSL': f"{rest['Q1909']['half_slope_at_of_electron_length']:.2f}", 'ONE': man(rest['Q1909']['one_per_cent_at_m'], -16),
    'GEV': f"{rest['Q1909']['one_per_cent_at_GeV']['fit to data']:.2f}", 'FP': man(rest['Q1910']['first_pair_V_per_m'], 16),
    'RLAS': f"{round(1 / parts['strongest_light']['over_E_S'], -2):,.0f}", 'BEND': man(rest['Q1910']['weak_field_law'], -4),
    'BT': man(rest['Q1910']['along_flux_1_per_cent_at_T'], 10), 'HUM': f"{parts['hum']['corner_Hz'] / 1e9:.0f}", 'TE': man(parts['bias']['ties']['electron'], -6),
    'SEC': man(2 * D / 3 ** .5 / C, -37, 3), 'NOI': man(parts['noise_per_voxel_eV']['half_a_quantum_eV'], 21),
}

# ---------------------------------------------------------------- numbers typed into the text: what the page says, and what the files say
edge, hard = parts['electron']['edge_Hz'], rest['Q1911']['hard_edge_Hz']
typed = [
    ('1.236 × 10²⁰ Hz', 1.236e20, edge, 5e-4), ('2.47 × 10²⁰ Hz', 2.47e20, parts['pair_threshold_Hz'], 2e-3), ('−321 dB', -321, J['tank']['Q1916']['two one-way lines']['dB'], 1e-3),
    ('at least 10¹⁶ voxels', 1e16, parts['electron']['length_m'] / D, .15), ('2.04 × 10³⁶ Hz along a contact', 2.04e36, hard[0], 3e-3), ('2.36 × 10³⁶ Hz along a cube axis', 2.36e36, hard[1], 2e-3),
    ('up to 0.91 of the cutoff', .91, J['light']['Q1902']['least'], 1e-3), ('3.86 × 10⁻¹³ m', 3.86e-13, parts['electron']['length_m'], 1e-3), ('8.69 dB', 8.69, J['electron']['Q1906']['dB_for_a_fade_length'], 1e-3),
    ('1.32 × 10¹⁸ V/m', 1.32e18, rest['Q1910']['E_S'], 3e-3), ('4.85 × 10⁻¹⁹ H', 4.85e-19, J['tank']['Q1916']['377 ohms']['for_one_electron_length']['L'], 1e-3),
    ('3.42 × 10⁻²⁴ F', 3.42e-24, J['tank']['Q1916']['377 ohms']['for_one_electron_length']['C'], 1e-3), ('12,906 Ω', 12906, J['tank']['Q1916']['h/2e^2']['ohm'], 1e-4),
    ('34 times as much', 34.26, J['tank']['Q1916']['h/2e^2']['ohm'] / 376.7303, 1e-3), ('3.03 × 10²⁵ Hz', 3.03e25, parts['bias']['ripple_Hz'], 2e-3), ('W 0.46, Z 0.52, top quark 0.99', .4616, parts['bias']['ties']['W'], 1e-3),
    ('−194 dBm/Hz', -194, parts['hum']['dBm_per_Hz'], 1e-3), ('1.15 fade lengths', 1.15, J['box']['Q1908']['under_the_edge']['depth_with_nine_tenths'], 1e-3), ('3 parts in 10¹⁷', 3e-17, parts['electron']['mismatch_at_a_voxel'], .01),
    ('1.7 times the pairs', 1.7, 10 ** rest['Q1910']['powers_of_ten_in_the_rate_for_one_per_cent_in_field'], .02), ('8.9 to 10 dB', 8.9, J['electron']['Q1906']['tunnel']['4.0'][1], 1e-3),
    ('400 to 850 times', 400, foam['Q1926']['over'][0], .01), ('400 to 850 times', 850, foam['Q1926']['over'][1], .01), ('52 to 59 dB', 52, foam['Q1926']['hold_back_db'][0], .01),
    ('52 to 59 dB', 59, foam['Q1926']['hold_back_db'][1], .01), ('150,000 to 320,000 Ω', 1.5e5, foam['Q1926']['ohms'][0], .02), ('150,000 to 320,000 Ω', 3.2e5, foam['Q1926']['ohms'][1], .01),
    ('about 7 × 10³⁶ Hz as soon as they lock', 6.6e36, foam['Q1927']['floor_Hz']['Kelvin'] * D / 7.0e-32, .02), ('1.8 times 1/137 of ħc', 1.8, foam['Q1923']['named']['Kelvin share'], .01),
    ('up to 1.41 times', 1.41, foam['Q1921']['own_speed'][1], .005), ('Closer than a quarter of the spacing', .25, more['pull_equals_noise_at']['Kelvin'], .05),
    ('under 7 × 10⁻³² m', 7e-32, TRIM, .02), ('500 times higher', 500, D / TRIM, .02), ('9 parts in 10¹⁵', 9e-15, pace['an_electron_leads_along_an_axis_by'], .03),
    ('370,000 times', 3.7e5, pace['over_what_is_allowed'], .02), ('3.7 PeV and not 2.5', 3.7e15, J['pace']['energies_eV']['cygnus_x3_light'], .01),
    ('8 held in full, and four failed', 8, sum(F['holds'].values()), 1e-9),
    ('About what one section holds in band', 1, max(r[3] for r in light1), .08), ('174 GeV', 174, parts['bias']['level_GeV'], 1e-3),
]
# version 2, a foam of voxels: numbers of version2/out/*.json
V = {n: json.loads((HERE.parent / 'version2' / 'out' / f'{n}.json').read_text()) for n in ('parts', 'bearing', 'marks', 'control')}
vp, vb, vm, vc = V['parts']['parts'], V['bearing'], V['marks'], V['control']
cd, unit = vp['c_over_d_Hz'], vp['hbar_c_over_d_J']
span = [r[k] for r in V['parts']['range'].values() for k in ('lumps_1_per_cent_c_over_d',)]
ends = [e for n, r in V['parts']['range'].items() if n != 'oblique' for e in r['end_c_over_d']]
miss = [abs(e) for n, r in V['parts']['range'].items() if n != 'oblique' for e in r['off_at_the_end']]
trade = [r['share_negative_of_ways_to_trade'] for r in vm['noise']]
runs = [r['seam_flux']['run_away'] / r['slack'] for r in vb['foam'] if 'without' in r['foam']]
typed += [
    ('2.9 × 10⁻⁴² F to its 14', 2.93e-42, vp['C_voxel_to_all_neighbours_F'], 2e-3), ('2.9 × 10⁻⁴³ F, its area', 2.93e-43, vp['C_large_F'], 2e-3), ('9.8 × 10⁻⁴⁴ F', 9.76e-44, vp['C_small_F'], 2e-3),
    ('1.1 × 10⁻³⁷ H, for the ring', 1.108e-37, vp['L_seam_H'], 1e-3), ('5.9 kJ, against 8.2 × 10⁻¹⁴ J', 5.887e3, vp['one_charge']['J'], 1e-3), ('2.2 × 10³⁹ Hz</td><td>Up to 7.4', 2.16e39, vp['corner_Hz']['large_wall'], 3e-3),
    ('3.1 × 10³⁹ Hz', 3.06e39, vp['corner_Hz']['small_wall'], 2e-3), ('2.0 × 10³⁹ Hz', 1.98e39, vp['corner_Hz']['seam'], 5e-3), ('Up to 7.4 × 10³⁸ Hz', 7.4e38, min(span) * cd, 5e-3),
    ('1.9 to 3.0 × 10³⁹ Hz', 1.93e39, min(ends) * cd, 5e-3), ('1.9 to 3.0 × 10³⁹ Hz', 3.01e39, max(ends) * cd, 5e-3), ('5 to 17% off', .052, min(miss), .01), ('5 to 17% off', .17, max(miss), .01),
    ('800 million times lower', 8.18e8, min(span) * cd / V['parts']['highest_light_Hz'], .01), ('none under 2.2 × 10³⁹ Hz', 2.22e39, V['parts']['all_waves_c_over_d']['others'][0] * cd, 5e-3),
    ('three quarters of it', .75, min(min(v) for v in V['parts']['electric_share_of_large_walls'].values()), 1e-5), ('all six foams', 6, len(V['parts']['long_waves']), 1e-9),
    ('by 133 dB. Without', -133, vm['tie']['amplitude_beside_amplitude_a_full_swing_dB'], 2e-3), ('2.4 × 10⁻⁴ Hz</td></tr>', 2.4e-4, vm['tie']['lights_floor_measured_Hz'], 1e-9),
    
    
    ('6 of every 7 ways', 6 / 7, vb['foam'][1]['slack_share'], .004),
    
    ('1.1 MJ a voxel', 1.146e6, V['parts']['all_waves_c_over_d']['noise_light_hbar_c_over_d'] * unit, 2e-3), ('1.4 to 2.2 GJ a voxel', 1.389e9, vb['store']['per_voxel_hbar_c_over_d']['Kelvin'][0] * unit, 2e-3),
    ('1.4 to 2.2 GJ a voxel', 2.161e9, vb['store']['per_voxel_hbar_c_over_d']['Kelvin'][1] * unit, 2e-3), ('at least a third of the ways', .37, min(trade), .01), 
]
# the control view: numbers of version2/out/control.json
even = [r['even_field']['area alone'] for n, r in vc['neutral']['offsets'].items() if 'without' in n]
back = vc['return']['Kelvin, endless']['by_grid']['48']
typed += [
    ('6 × 10⁻⁷⁴ s', 6.2e-74, vc['lag']['tau_for_one_e_fold_s'], .01), ('under 3 parts in 10³⁴', 2.7e-34, vc['lag']['over_time_across_a_voxel'], .015), ('light of 3.7 PeV would have grown almost', 3.735e15, J['pace']['energies_eV']['cygnus_x3_light'], 1e-6),
    ('5.5 × 10²² V', 5.47e22, vc['neutral']['one_charge_neighbours_held_V'], 1e-3), ('exactly one seventh', 1 / 7, (4 * back[0] + 3 * back[1]) / 7, 1e-9), ('it is 20%, for a small one 7%', .1974, back[0], 1e-3),
    ('it is 20%, for a small one 7%', .0701, back[1], 1e-3), ('1.022 MeV apart', 1.022, vc['chart']['d_and_q_apart_MeV'], 1e-4), ('1.8 × 10⁻¹⁹ of it a voxel', 1.813e-19, vc['chart']['one_voxel'], 1e-3),
    ('it is 0.58 of the way out', .577, vc['chart']['out_from_the_middle_by_speed']['0.5'][0], 2e-3), ('about 4,900 swings', 4860, vc['bias']['swings_to_one_over_e_of_the_energy'], 1e-3),
    ('by about 10% of the spacing', .0976, sum(r['together_rms'] + r['alone_rms'] for r in even) / 2 / len(even), .02), 
    ('Equal, to 4 parts in 10²⁰', 3.74e-20, J['pace']['long_waves_alone']['3.735 PeV']['light_may_lead_by'], 2e-3), ('174 GeV</td><td>Measured, put in', 174, parts['bias']['level_GeV'], 1e-3),
]
# the nearest real part and what could hold a wall open: numbers of junctions.json, the gap_*.json and the spin_*.json of version2/out
X = {n: json.loads((HERE.parent / 'version2' / 'out' / f'{n}.json').read_text()) for n in ('junctions', 'gap_rest', 'spin_angles', 'spin_cube', 'spin_light', 'spin_squeeze')}
nets, least, firm = [X['junctions']['nets'][k] for _, k in ci_holders.ROWS], X['spin_cube']['two halves'], {f"{r['gap']:.3f}": r for r in X['spin_squeeze']['rest_at_eight_reaches'] if r['which'] == 'fewest charges' and r['found']}
beat, thin = X['spin_squeeze']['beat_J'], X['spin_light']['one_thickness_kelvin'].values()
flux = [q for r in vb['shape'].values() for q in r['charges_per_flux_for_377']]
typed += [
    ('0.15 to 0.19% slower', .0015, min(thin), .01), ('0.15 to 0.19% slower', .0019, max(thin), .025), ('82 to 280 times above', 82, min(r['times'] for r in nets), .005), ('82 to 280 times above', 280, max(r['times'] for r in nets), .01),
    ('9 to 17 times in ohms', 9, min(r['ohms_times'] for r in nets), .02), ('9 to 17 times in ohms', 17, max(r['ohms_times'] for r in nets), .02), ('to grow 7 to 13 times', 7, X['junctions']['ledger']['gap']['share_must_grow'][0], .02),
    ('to grow 7 to 13 times', 13, X['junctions']['ledger']['gap']['share_must_grow'][1], .02), ('24 to 97 charges', 24, min(flux), .01), ('24 to 97 charges', 97, max(flux), .01), ('by 95 degrees or more', 95, X['spin_angles']['turn_degrees'], .002),
    ('8,000 to 2.7 million beats', 8000, firm['0.333']['energy_inside_beats'], .01), ('8,000 to 2.7 million beats', 2.7e6, firm['0.100']['energy_inside_beats'], .02), ('4 × 10⁹ to 1.2 × 10¹² J a voxel', 4e9, firm['0.333']['energy_inside_beats'] * beat, .12),
    ('4 × 10⁹ to 1.2 × 10¹² J a voxel', 1.2e12, firm['0.100']['energy_inside_beats'] * beat, .04), ('4.5 × 10⁵ J here', 4.5e5, beat, .005), ('noise holds 2.5 of them', 2.5, V['parts']['all_waves_c_over_d']['noise_light_hbar_c_over_d'], .02),
    ('to 0.41 to 0.74 of its width', .41, min(r['gives_way_at_gap'] for r in firm.values()), 1e-6), ('to 0.41 to 0.74 of its width', .74, max(r['gives_way_at_gap'] for r in firm.values()), 1e-6),
    ('0.44 to 29 beats', .44, firm['0.333']['out_beats'], .01), ('0.44 to 29 beats', 29, firm['0.100']['out_beats'], .02), ('<td>5.4 beats</td>', 5.4, X['junctions']['ledger']['pays']['tie_up_a_foam_voxel_beats'], .01),
    ('2.9 in a million', 2.9e-6, parts['bias']['ties']['electron'], .02), ('some 1,400 times less than here', 1400, 7.0e-32 / (3 * 1.616255e-35), .035), ('take more than 320 dB', -320, J['tank']['Q1916']['two one-way lines']['dB'], .005),
]
for share, key, few, held in (('1/2', '0.500', '2', None), ('1/3', '0.333', '14', '520'), ('1/4', '0.250', '57', '2,000'), ('1/5', '0.200', '150', '4,900'), ('1/10', '0.100', '3,300', '62,000'), ('1/20', '0.050', '177,000', None)):
    row = f'<td>{share}</td><td class="num2">{few}</td><td class="num2' + (f'">{held}</td>' if held else ' no">not worked</td>')
    typed.append((row, float(few.replace(',', '')), least[key]['fewest_charges']['charges'], .03))
    if held:
        typed.append((row, float(held.replace(',', '')), firm[key]['charges'], .03))
src = (HERE / 'ci_page.src.html').read_text()
for words, said, found, tol in typed:
    assert words in src, words
    assert abs(said / found - 1) <= tol, (words, said, found)

pan = ci_draw.panels()
alts = ('Series coils in a line, and from each node a capacitor and a coil to a shared ground', 'Two one-way lines, one running right and one left, with gyrators between them',
        'A coil and a capacitor in the line, and a coil beside a capacitor to ground, repeated')
fill['WHOLE'] = ci_draw.whole().svg('', 'class="big" role="img" aria-label="Circuit of the vacuum: above, light’s line of ring coils and contact capacitors with its noise, its charged loads and the pair clamp; '
                                    'below, the electron’s two one-way lines tied by a gyrator in each voxel, standing on the vacuum’s bias of 174 GeV"')
fill['WHOLE1'] = ci_draw.whole(True).svg('', 'class="small" role="img" aria-label="The same circuit, one voxel wide: light’s ring coil and contact capacitor above, the electron’s two one-way lines and gyrator below"')
for n in range(3):
    fill[f'T{n+1}'] = pan[n].svg('', f'role="img" aria-label="{alts[n]}"')

fill['SLICE'], fill['SEAM'] = ci_foam.slice_svg(), ci_foam.seam_svg()
fill['TRIO1'], fill['TRIO2'], fill['PUSH'], fill['FAR'], fill['DATE'] = ci_holders.trio_svg(True), ci_holders.trio_svg(False), ci_holders.push_svg(), ci_holders.far_rows(), UPDATED
v2alt = ('A patch of foam as a circuit. Every voxel is a node joined to its walls, every wall a pair of plates, every seam a ring with a coil. Five red numbers mark what is missing: '
         '1 arrows that push a wall open and pull it shut, 2 two halves that run both ways, 3 three strokes across a wire for three phases, 4 a rotor that turns by half a turn, 5 arrows up for gravity')
for key, narrow in (('FOAM', False), ('FOAM1', True)):
    fill[key] = v2_draw.foam_circuit(narrow)[0].svg('', f'class="{"small" if narrow else "big"}" role="img" aria-label="{v2alt}"')

ctlalt = ('Version 2 as a control diagram. The electron is a ring of two halves joined by two ties. Light is a ring of two integrators, one for a wall’s charge and one for a seam’s flux, with the pair clamp as a limiter. '
          'Three outer loops below set the parts. The bias of 174 GeV, a measured number held by its own spring, sets the tie. The balance of plus and minus has to be exactly zero and is kept by a mirror. '
          'The gap of every wall sets C and L, and in red stands what might hold it: full shells of charge')
for key, narrow in (('CTL', False), ('CTL1', True)):
    fill[key] = v2_control_draw.cascade(narrow, now=True).svg('', f'class="{"small" if narrow else "big"}" role="img" aria-label="{ctlalt}"')
nalt = ('A node V held by six capacitors to six neighbors', 'Three coils, red, green and blue, that meet in one point with no wire leading away', 'A red arrow hops from one voxel through a wall to the next, and blue arrows lead back through that wall and through the voxels around')
for n, q in enumerate(v2_control_draw.neutrals()):
    fill[f'N{n+1}'] = q.svg('', f'role="img" aria-label="{nalt[n]}"')

cv = J['check']['curves']
rows = [  # name, from, to, what the dot says, met by a measurement, color
    ('Light: lowest floor it could have', parts['floor_of_light_at_most_Hz'], None, 'under ' + sci(parts['floor_of_light_at_most_Hz']) + ' Hz', 1, '--light'),
    ('The line’s noise passes the sky’s 2.7 K glow', parts['hum']['corner_Hz'], None, f"{fill['HUM']} GHz", 1, '--light'),
    ('Electron: cutoff, its rest energy', edge, None, sci(edge, 3) + ' Hz', 1, '--el'),
    ('Pairs: twice that', parts['pair_threshold_Hz'], None, sci(parts['pair_threshold_Hz'], 3) + ' Hz', 1, '--el'),
    ('Ripple of the bias', parts['bias']['ripple_Hz'], None, sci(parts['bias']['ripple_Hz'], 3) + ' Hz', 1, '--mut'),
    ('Highest light seen', parts['highest_light_Hz'], None, sci(parts['highest_light_Hz']) + ' Hz', 1, '--light'),
    ('Light: a pulse runs 1% late', rest['Q1911']['pulse_1_per_cent_Hz'][0], None, 'from ' + sci(rest['Q1911']['pulse_1_per_cent_Hz'][0]) + ' Hz', 0, '--light'),
    ('Light: cutoff', hard[0], hard[1], f'at least {hard[0]/1e36:.2f} to {hard[1]/1e36:.2f} × 10³⁶ Hz', 0, '--light'),
]
rows = [(r[0], r[1], r[2], raised(r[3]), *r[4:]) for r in rows]
fill['DATA'] = json.dumps(dict(lx=cv['light_x'], l1=cv['light']['1'], l10=cv['light']['10'], ex=cv['electron_x'], e3=cv['electron']['3'], e10=cv['electron']['10'], map=rows), ensure_ascii=False, separators=(',', ':'))

html = re.sub(r'\{\{(\w+)\}\}', lambda m: fill[m[1]], src)
assert '{{' not in html and '—' not in html
cut = re.split(r'(<script.*?</script>|<style.*?</style>|<title>.*?</title>|<svg.*?</svg>|<[^>]+>)', html, flags=re.S)
html = ''.join(q if n % 2 else raised(q) for n, q in enumerate(cut))
Path(sys.argv[1]).write_text(html)
print(len(html), 'characters;', len(typed), 'typed numbers agree with the files')
print({k: v for k, v in fill.items() if len(v) < 30})
