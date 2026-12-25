"""The seventeen fixed lines against the stored numbers. Prints what each line says in numbers and whether it holds."""
import numpy as np
import mo_lib as m

L = m.load
sm, lv, fs, kv, co, fz, hv, la, tu, se = (L(n) for n in ('seam', 'levels', 'foam_sum', 'foam_kelvin', 'foam_corner', 'frozen', 'halves', 'lane', 'facing_turn', 'facing_seam'))
foams = sum((L(f'foam_part{p}') for p in range(4)), [])
fac = sum((L(f'facing_part{p}') for p in range(4)), [])
ten = [r for r in foams if r['rule'] == 'gap' and r['N'] == 200]
out = {}


def line(q, text, **clauses):
    ok = all(clauses.values())
    out[q] = dict(holds=bool(ok), clauses={k: bool(v) for k, v in clauses.items()}, text=text)
    print('%s %-6s %s%s' % (q, 'HOLDS' if ok else 'FAILS', text, '' if ok else '   <- ' + ', '.join(k for k, v in clauses.items() if not v)))


a = sm['alike']
line('Q2100', '%d rest states at %.4f J, steps %s, %.3f of the wish as strain; one round %+.0f, two rounds %+.0f' % (
    a['states'], a['level'], [round(abs(x[0]), 3) for x in a['steps']], a['share_of_wish_kept_as_strain'], sm['rounds']['1'], sm['rounds']['2']),
    two_states=a['states'] == 2, thirds=all(abs(abs(y) - 120) < 1e-4 for x in a['steps'] for y in x), half=abs(a['share_of_wish_kept_as_strain'] - .5) < 1e-9,
    moebius=sm['rounds']['1'] == -1 and sm['rounds']['2'] == 1)
r = sm['rule']
line('Q2101', 'the rule is wrong in %d of %d; its edge is right to %.0e; a loop with one wall from 2 pi L I = %.5f quanta on' % (r['wrong'], r['sets'], r['edge_worst'], r['one_wall']),
     rule=r['wrong'] == 0, edge=r['edge_worst'] < 1e-6, one_wall=abs(r['one_wall'] - 1) < 1e-3)
st = sm['ring']['states']
fl = [x['flux_median'] for x in sm['foam']]
line('Q2102', 'ring: %.4f to %.4f of a quantum, walls %.2f to %.2f degrees off; seams at the edge: %.1e to %.1e alone (median by foam), at rest in ten foams 99 in 100 under %.1e, %.2f in 1,000 over 1e-4' % (
    min(x['flux'] for x in st.values()), max(x['flux'] for x in st.values()), min(min(x['off']) for x in st.values()), max(max(x['off']) for x in st.values()),
    min(fl), max(fl), fz['flux']['p99'], 1000 * fz['flux']['over']),
    ring_flux=min(x['flux'] for x in st.values()) > .49, ring_walls=max(max(x['off']) for x in st.values()) < 1, seam_flux=max(fl) < 1e-4 and fz['flux']['p99'] < 1e-4)
edge = [x['J_over_move'] for x in sm['foam']]
at = [x for x in lv['alone'] if min(edge) * .99 < x['J_over_E2'] < max(edge) * 1.01]
times = lv['keep']['times_edge']
line('Q2103', 'at the edge (J over the cost of a move %.3f to %.3f): mean square of the hand %s, turned over %s times a second; one second asks for %.0f to %.0f times the edge' % (
    min(edge), max(edge), [round(x['hand2'], 3) for x in at], ['%.2g' % x['per_second'] for x in at], times[0], times[1]),
    size=all(.25 <= x['hand2'] <= .40 for x in at), pace=all(x['per_second'] > 1e34 for x in at), keep=3000 <= times[0] and times[1] <= 60000)
p = lv['pair']
u = lv['unlike']
line('Q2104', 'nought and three charges more: levels %.2f to %.1f J apart; one or two more: at most %.0e; one wall unlike by x: %.3f to %.3f times x J; both ways one real number' % (
    min(x['split_over_J'] for x in p if x['N'] % 3 == 0), max(x['split_over_J'] for x in p if x['N'] % 3 == 0), max(abs(x['split_over_J']) for x in p if x['N'] % 3),
    min(x['split_over_xJ'] for x in u), max(x['split_over_xJ'] for x in u)),
    pair=max(abs(x['split_over_J']) for x in p if x['N'] % 3) < 1e-9, split=min(x['split_over_J'] for x in p if x['N'] % 3 == 0) > 1e-3,
    unlike=.5 <= min(x['split_over_xJ'] for x in u) and max(x['split_over_xJ'] for x in u) <= 1, both_ways=lv['ways']['real'] == 0)
allc = np.array([r['corners'] for r in foams if 'corners' in r] + [r['corners'] for r in co['corner_rule']])
line('Q2105', '%d corners looked at: %d with none, %d with two, %d with one, three or four; running on broken at %d' % (
    allc.sum(), allc[:, 0].sum(), allc[:, 2].sum(), allc[:, [1, 3, 4]].sum(), sum(r['broken'] for r in foams) + sum(r['broken'] for r in co['corner_rule'])),
    none_or_two=allc[:, [1, 3, 4]].sum() == 0, runs_on=sum(r['broken'] for r in foams) + sum(r['broken'] for r in co['corner_rule']) == 0)
w = kv['lowest_wave']
line('Q2106', 'lowest wave gets %.4f of the wish, the box %.4f, hand %.0f; change-over between %.2f and %.2f, by area over gap %.3f' % (
    w['share'], kv['a circle']['of_wish'], kv['a circle']['hand'], max(s[0] for s in kv['scan'] if s[2] < 91), min(s[0] for s in kv['scan'] if s[2] > 179), w['ratio_gap']),
    share=abs(w['share'] - .6) < .005, none=kv['a circle']['hand'] == 0, turn=max(s[0] for s in kv['scan'] if s[2] < 91) < 1.5 < min(s[0] for s in kv['scan'] if s[2] > 179), three=abs(w['ratio_gap'] - 3) < .01)
hd, pl, th, wi = ([r[k] for r in ten] for k in ('hand', 'plus', 'three_phase', 'circle'))
line('Q2107', 'ten foams: a hand on %.3f to %.3f of the seams; of these %.3f plus, all ten together (single foams %.3f to %.3f); three-phase %.4f to %.4f, chance %.4f; %.3f to %.3f of the wish' % (
    min(hd), max(hd), np.average(pl, weights=hd), min(pl), max(pl), min(th), max(th), co['chance']['three_phase'], min(wi), max(wi)),
    hand=.20 <= min(hd) and max(hd) <= .45, both_alike=abs(np.average(pl, weights=hd) - .5) < .05, three=max(th) < .04, wish=.45 <= min(wi) and max(wi) <= .65)
ball, sign = [r['ball'] / r['circle'] for r in ten], [r['sign'] / r['circle'] for r in ten]
wp = kv['weaire_phelan_2_gap']['shares']
line('Q2108', 'ten foams: a ball lowers by %.1f to %.1f per cent, a sign raises by %.1f to %.1f; Kelvin nought and nought; Weaire and Phelan %.1f and %.1f' % (
    100 * (min(ball) - 1), 100 * (max(ball) - 1), 100 * (1 - max(sign)), 100 * (1 - min(sign)), 100 * (wp['a ball'] / wp['a circle'] - 1), 100 * (1 - wp['a sign'] / wp['a circle'])),
    ball=max(ball) < 1.1 and wp['a ball'] / wp['a circle'] < 1.1, sign_in_ten=min(sign) > .9, sign_in_weaire_phelan=wp['a sign'] / wp['a circle'] > .9)
f, g = fz['as_fixed'], fz['hands_alone']
line('Q2109', 'over 1 m %.1e T (hands alone %.1e), over an atom %.1e T (%.1e), way held %.1e m (%.1e), currents at least %.1e (%.1e) times weaker' % (
    f['ball_1m'], g['ball_1m'], f['ball_atom'], g['ball_atom'], f['way'], g['way'], f['weaker'], g['weaker']),
    metre=all(1e-6 <= x['ball_1m'] <= 5e-5 for x in (f, g)), atom=all(1e9 <= x['ball_atom'] <= 5e10 for x in (f, g)), way=max(f['way'], g['way']) < 1e-17, weaker=min(f['weaker'], g['weaker']) > 1e15)
b = [x for x in lv['flux'] if x['J_over_E2'] < .2]
line('Q2110', 'at the edge the loops answer with %s of light\'s own coil (half-turn walls, pulls in) and %s (plain, pushes out)' % (
    ['%.1e' % x['over_light'] for x in b if x['walls'] == 'half turn'], ['%.1e' % x['over_light'] for x in b if x['walls'] == 'plain']),
    small=max(abs(x['over_light']) for x in b) < 1e-4, inward=all(x['over_light'] < 0 for x in b if x['walls'] == 'half turn'), outward=all(x['over_light'] > 0 for x in b if x['walls'] == 'plain'))
h = hv['mirror']
line('Q2111', 'mirror: hand same to %.0e, halves change places to %.0e; time backward: hand turned over to %.0e, halves stay to %.0e' % tuple(max(x[k] for x in h) for k in ('mirror_keeps_hand', 'mirror_swaps_halves', 'time_turns_hand', 'time_keeps_half')),
     hand_mirror=max(x['mirror_keeps_hand'] for x in h) < 1e-9, hand_time=max(x['time_turns_hand'] for x in h) < 1e-9, half_mirror=max(x['mirror_swaps_halves'] for x in h) < 1e-9, half_time=max(x['time_keeps_half'] for x in h) < 1e-9)
q = hv['rounds']
k = hv['waves_0.01']
line('Q2112', '%d seams of %d foams: half a turn left to %.0e, at right angles to %.0e, two rounds minus to %.0e, four home to %.0e; long waves: spin along the way %+.4f and %+.4f, pace %.5f and %.5f' % (
    sum(x['seams'] for x in q), len(q), *[max(x[c] for x in q) for c in ('half', 'right', 'two', 'four')], k['one']['spin_along'][0], k['other']['spin_along'][0], k['one']['pace'][0], k['other']['pace'][0]),
    seams=max(x[c] for x in q for c in ('half', 'right', 'two', 'four')) < 1e-9, spins=abs(k['one']['spin_along'][0] + 1) < 1e-6 and abs(k['other']['spin_along'][0] - 1) < 1e-6, pace=abs(k['one']['pace'][0] - k['other']['pace'][0]) < 1e-9)
R = la['regions']
one, two, flat = ([x for x in R if x['case'].startswith(c)] for c in ('one', 'other', 'flat'))
line('Q2113', 'held at the line: %s with a hand, %s without; all on one sort (%+.3f, %+.3f); half of it within %.2f to %.2f widths, root mean square %.2f to %.2f; level against wave number %s; width %.1f fm' % (
    sorted({x['held'] for x in one + two}), sorted({x['held'] for x in flat}), min(x['sort'] for x in one), max(x['sort'] for x in two), min(x['half_within'] for x in one + two), max(x['half_within'] for x in one + two),
    min(x['rms'] for x in one + two), max(x['rms'] for x in one + two), [(x['k'], [round(y, 4) for y in x['levels']]) for x in la['along'] if abs(x['k']) == .05], la['width_fm']),
    one_only={x['held'] for x in one + two} == {1}, none={x['held'] for x in flat} == {0}, one_way=all(len(x['levels']) == 1 and abs(abs(x['levels'][0]) - abs(x['k'])) < 1e-6 for x in la['along']),
    hand_says=all(np.sign(x['levels'][0] * x['k']) == (1 if x['case'] == 'one hand' else -1) for x in la['along'] if x['levels']), wide=.5 < min(x['half_within'] for x in one + two) and max(x['rms'] for x in one + two) < 2)
line('Q2114', 'ways to turn: %d round a seam (uneven ones %s), smoke ring slips %.0e, flat gears %.1f; corners %s; %d whole foams %s' % (
    tu['seam']['ways'], tu['uneven_seams'], tu['seam']['smoke_ring_slip'], tu['seam']['flat_gears_slip'], tu['corners']['ways'], len(tu['foams']), sorted({x['ways'] for x in tu['foams']})),
    seam=tu['seam']['ways'] == 3 and tu['uneven_seams'] == [3], ring=tu['seam']['smoke_ring_slip'] < 1e-9, corner=tu['corners']['ways'] == [0], foams={x['ways'] for x in tu['foams']} == {0})
r4 = [x for x in fac if x['kind'] == 4 and 'without' in x['foam']]
lr, la4 = [x['from_random'] for x in r4], [x['from_alike'] for x in r4]
line('Q2115', 'held at random %.3f to %.3f; lone seam %.3f J without, %.3f with a half turn; ten foams let go: alike %.2f to %.2f from random starts, %.2f to %.2f from alike ones, half turn left at %.2f to %.2f' % (
    min(x['held_at_random'][0] for x in r4), max(x['held_at_random'][0] for x in r4), se['four lobes, none']['level'], se['four lobes, half turn']['level'],
    min(x['order'] for x in lr), max(x['order'] for x in lr), min(x['order'] for x in la4), max(x['order'] for x in la4), min(x['half_left'] for x in lr + la4), max(x['half_left'] for x in lr + la4)),
    random=.48 <= min(x['held_at_random'][0] for x in r4) and max(x['held_at_random'][0] for x in r4) <= .52, lone_seam=se['four lobes, none']['level'] < se['four lobes, half turn']['level'],
    foams_alike=min(x['order'] for x in lr) > .9, foams_rid_of_it=max(x['half_left'] for x in lr) < .05)
dr = [x for x in lv['drain'] if x['J_over_E2'] < .2 and x['swings'] < 1e30]
line('Q2116', 'seam: %.2f to %.2f J set free, half a wall; ring %.2f to %.2f eV, %.2f per cent stays in its field; light has it after %.1e swings at the least' % (
    min(x['set_free_J'] for x in sm['foam'] if x['wall_J'] > 1), max(x['set_free_J'] for x in sm['foam']), min(x['set_free_eV'] for x in st.values()), max(x['set_free_eV'] for x in st.values()),
    100 * st['three alike']['field_eV'] / st['three alike']['set_free_eV'], min(x['swings'] for x in dr)),
    ring=6 < st['three alike']['set_free_eV'] < 8, field=st['three alike']['field_eV'] / st['three alike']['set_free_eV'] < .01, swings=min(x['swings'] for x in dr) > 1e5)
print('%d of %d hold' % (sum(x['holds'] for x in out.values()), len(out)))
m.save('verdicts', out)
