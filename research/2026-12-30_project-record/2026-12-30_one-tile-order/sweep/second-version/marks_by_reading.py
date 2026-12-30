"""The two orders without repeats, graded by the map's rule: 70 meter readings, five marks, 16 lines
(`key-framings/hardware-map/graded-by-readings/RULE.md`, version 2 of 2026-12-30 as the audit thread settled it at 18:06 UTC). The rule is checked by another Claude.
THE MARKS HERE ARE MINE, and nobody has checked them.
'shaped' = the order that one shape forces in space, on the version whose links feel the shape (the kinds of contact differ in strength, a contact and its
mirror contact don't). If no link feels it, these are neat rows and the marks are theirs. 'ico' = icosahedral order from one kind of part, with one even stuff
filling all the room (a wall's capacitor is its area over the distance between the two middles).
Since the settling a reading on an electron waits for line 7 wherever nobody has shown an electron like ours (R6, as on links). Here there is only a first sum
(scripts/after_electron.py), and a sum that nobody has checked is a lead (R5). So those readings wait. IF_IT_HOLDS says what they would become.
Nothing in the map's folder is written to. Run: python3 marks_by_reading.py            prints both, beside neat rows, and writes ../out/marks-by-reading.tsv
     python3 marks_by_reading.py FOLDER     adds both to a private copy of the map's five tables, for the sweep
     python3 marks_by_reading.py FOLDER suppose     the same with the marks that they would have if the first sum of an electron holds"""
import sys, os, collections; sys.dont_write_bytecode = True
MAPDIR = '/mnt/project-files/key-framings/hardware-map/graded-by-readings'; sys.path.insert(0, MAPDIR)
import marks as G
put, IDS, READ, M, KEEP = G.put, G.IDS, G.READ, G.M, G.KEEP
SUM = "an electron there is a first sum that nobody has checked (scripts/after_electron.py)"
PACE = SUM + ". With a stack of stages one is left, and its top speed evens out in bulk. One setting would make it light's, 19 digits"
NOG = "gravity isn't there"; NOC = "no proton there, because nobody has run color on links that feel the order"
def both(line, mark, why, **one):
    for k in ('shaped', 'ico'): put(k, line, mark, why, **{i: v for i, v in one.items()})
OLD = "these parts don't grow. That's gravity's job, and it isn't there"; LONE = ('wait 7', 'parts that stay hand nothing out. But ' + SUM)
put('shaped', 1, 'wait 9', OLD + '. A single new part finds no place to go in; the one growth step the order knows splits every part into eight at once', lone_electron=LONE)
put('ico', 1, 'wait 9', OLD + '. New parts by local growth leave line faults (arXiv 1604.02479)', lone_electron=LONE)
LC = "a capacitor on each wall and a coil on each edge, both told. Worked out here for long waves, checked by another Claude (independent-audit/one-tile-order-2026-12-30)"
put('shaped', 2, 'in', LC, ohms=('in', 'a setting'), one_pace_colors=('in', 'long waves only. At 1e-31 m light of 1e12 eV falls behind by some 1e-26, and 1.0e-17 is allowed'), light_weight=('in', 'a full turn of the phase is no turn'),
    light_not_turned=('in', "every filling has one hand, but a contact and its mirror contact are told to be equally strong, and a link feels only its own wall. Else the difference has to be trimmed to some 16 digits"), ohms_near_mass=('wait 9', NOG))
put('ico', 2, 'in', LC, ohms=('in', 'a setting'), light_weight=('in', 'a full turn of the phase is no turn'), light_not_turned=('in', 'the order looks the same in a mirror'), ohms_near_mass=('wait 9', NOG))
put('shaped', 3, 'wait 7', PACE, turn_light_clock=('in', "long waves run alike all ways, because the shape turns the parts. What's left falls fourfold with each doubling"), gravity_rest_2=('wait 9', NOG))
put('ico', 3, 'wait 7', PACE, turn_light_clock=('in', "long waves run alike all ways by symmetry, and with one even stuff filling all the room a slide doesn't spoil it. With all links alike a slide takes a trim of 18 digits here, and of 32 by the X-ray angles of far blazars"), gravity_rest_2=('wait 9', NOG))
both(4, 'wait 12', NOC, electron_life=('wait 7', KEEP + '. But ' + SUM))
ALIKE = ('wait 7', 'the sign rule is put on the net. But ' + SUM)
put('shaped', 5, 'in', 'half a unit of turning is put on the net. The parts lie on cubes, so the loops for the sign rule are those of rows', never_alike=ALIKE)
put('ico', 5, 'in', 'half a unit of turning is put on the net. The sign rule needs loops of links, and they are there', never_alike=ALIKE)
both(6, 'wait 9', NOG, no_drift=('in', 'parts that stay keep their settings'))
both(7, 'open', 'a first sum here (scripts/after_electron.py), checked by nobody: a stack of stages keeps an electron light. With links that feel the shape each further stage leaves 0.52 to 0.54 of the weight, against 0.50 on cubes. With one even stuff filling all the room it is as on cubes, on any set of points')
both(8, 'open', 'hangs on lines 7 and 12')
both(9, 'open', "nobody has looked for gravity's waves there", dragged_gyro=('open', "missed if the links carry alike both ways. An order can't flow without breaking, so links that lean are the one way left"))
both(10, 'in', 'the whole has one state, told')
both(11, 'open', "nobody has shown it. Losing the repeats cures no twin: worked here for the plain hop, eight light halves on cubes and some 475 in icosahedral order")
put('shaped', 12, 'open', 'nobody has run color on links that feel the order. Two searches found no one')
put('ico', 12, 'open', 'nobody has run color on such an order. On random points it has been run with the same rule for the walls, and there a plain half got a large weight of its own (hep-lat/0602021). A stack was not tried')
COPY = ('wait 7', 'copies can be told, each with a share of its own in the stack. But ' + SUM); NU = 'neutrinos with left halves only fall under line 11'
both(13, 'wait 11', NU, muon_electron=COPY, tau_electron=COPY, muon_no_flash=('wait 7', 'nothing in the order turns one copy into another. But ' + SUM))
both(14, 'wait 9', "three directions go in with the shape, but no gravity runs there", push_by_square=('in', 'laid out in three directions, and the push falls with the square over long distances (the sweep\'s light bench; for unlike links by the evenness of the bulk)'))
both(15, 'open', 'starts open on every kind'); both(16, 'open', 'starts open on every kind')
MINE = ('shaped', 'ico'); MET = ('itself', 'in', 'trim')
IF_IT_HOLDS = {i: 'in' for i in ('lone_electron', 'electron_life', 'never_alike', 'electron_weight', 'flash_for_weight', 'positron_weight', 'pair_flashes', 'muon_electron', 'tau_electron', 'muon_no_flash')}
IF_IT_HOLDS.update({i: 'trim' for i in ('turn_electrons', 'electrons_ahead', 'light_ahead', 'fast_ions', 'fast_muons')})          # one setting, 19 digits. Time as a fourth like direction would spare it: a lead that nobody has checked (scripts/after_four_ways.py, after_mirror.py)
def lines(k): return {l: G.state(k, l) for l in IDS}
def tally(k):
    c = collections.Counter(G.five(s[0]) for s in lines(k).values()); got = [M[(k, i)][0] for _, i in READ]; met = [i for _, i in READ if M[(k, i)][0] in MET]
    return [c[x] for x in G.FIVE] + [len(met), len(G.ONLY & set(met)), sum(g == 'open' or g.startswith('wait') for g in got), sum(g == 'fails' for g in got)]
def supposing(k):
    """the same tally if the first sum of an electron holds. The marks themselves stay as they are"""
    keep = dict(M)
    for i, g in IF_IT_HOLDS.items():
        assert (k, i) in M and (M[(k, i)][0] == 'wait 7' or i in IDS[7]), i
        M[(k, i)] = (g, 'supposing')
    r = tally(k), lines(k); M.clear(); M.update(keep); return r
# one short reason for each line, for the form that the sweep reads. They go into a private copy only
WAIT = ' An electron there is a first sum that nobody has checked, so what is read on one waits for line 7'
WHY = {
 1: ("These parts don't grow, so the oldest light waits for line 9." + WAIT,)*2,
 2: ("Light's two waves at one pace, from a capacitor on each wall and a coil on each edge. How the ohms do near a mass waits for line 9",)*2,
 3: ("Long waves run alike all ways, because the shape turns the parts." + WAIT, "Long waves run alike all ways by symmetry." + WAIT),
 4: ("The same rule on each link, a full turn of the phase is no turn. No proton there yet, that waits for line 12." + WAIT,)*2,
 5: ("Half a unit of turning is put on the net. The sign rule needs loops of links, and they are there." + WAIT,)*2,
 6: ("1/137 stays put, because parts that stay keep their settings. The other two are gravity's and wait for line 9",)*2,
 7: ("A first sum here, checked by nobody: a stack of stages keeps an electron light there, too",)*2,
 8: ("Hangs on lines 7 and 12",)*2,
 9: ("Nobody has looked for gravity's waves there. Links that carry alike both ways miss the gyroscope, and an order can't flow, so leaning links are the one way left",)*2,
 10: ("The same, told",)*2, 11: ("Nobody has shown it. Losing the repeats cures no twin",)*2, 12: ("Nobody has run color on links that feel the order",)*2,
 13: ("Copies can be told, but the electron there is a first sum that nobody has checked. The neutrinos wait for line 11",)*2,
 14: ("Three directions go in with the shape, and the push between charges falls right. How gravity falls waits for line 9", "Three directions go in with the order, and the push between charges falls right. How gravity falls waits for line 9"),
 15: ("Starts open on every kind",)*2, 16: ("Starts open on every kind",)*2}
OPEN = ('open', 'open', "Open on the map: nobody has shown it on this kind, so nobody can say where it sits")
LB = {2: ('bulk', 'comes out', "From walls and seams, as for rows. The evenness comes out in bulk, though no part has it"), 3: ('bulk', 'half', "Directions are hidden by the order. An electron's top speed would be set by one number"),
      5: ('bulk', 'comes out', 'With a sign rule for loops, picked out of two'), 6: ('part', 'put in', 'Each link keeps its settings'),
      10: ('whole', 'put in', 'The same'), 14: ('bulk', 'put in', 'Three directions come with the shape')}
def append(folder, suppose=False):
    """adds both orders to a private copy of the map's tables, in the map's own columns"""
    if suppose: M.update({(k, i): (g, 'supposing that the first sum of an electron holds') for k in MINE for i, g in IF_IT_HOLDS.items()})
    assert not os.path.abspath(folder).startswith(('/mnt/project-files/key-framings', '/mnt/project-files/calibrate-or-calculate'))
    def add(name, rows):
        with open(os.path.join(folder, name), encoding='utf-8') as f: head = f.readline().rstrip('\n').split('\t')
        with open(os.path.join(folder, name), 'a', encoding='utf-8', newline='\n') as f:
            for d in rows: f.write('\t'.join(str(d.get(h, '')) for h in head) + '\n')
    S = {(k, l): G.state(k, l) for k in MINE for l in IDS}
    add('cells.tsv', [dict(line=l, kind=k, mark=G.OLD[S[k, l][0]], reason=WHY[l][n], source='one-tile-order/sweep/marks_by_reading.py', before='new', state=S[k, l][0], met=S[k, l][1], of=S[k, l][2]) for l in IDS for n, k in enumerate(MINE)])
    add('local-bulk.tsv', [dict(zip(('line', 'kind', 'local_or_bulk', 'putin_or_comesout', 'reason', 'source'), (l, k, *LB.get(l, OPEN), 'one-tile-order/result.md'))) for l in IDS for k in MINE])
    add('marks-by-reading.tsv', [dict(line=l, reading=i, kind=k, mark=M[(k, i)][0], only_sets='yes' if i in G.ONLY else '', why=M[(k, i)][1]) for l, i in READ for k in MINE])
    add('counts.tsv', [dict(zip(('met', 'in part', 'trimmed', 'missed', 'open', 'readings_met', 'of_them_only_set_a_number', 'readings_open', 'readings_missed'), tally(k)), kind=k, digits_trimmed='not worked out') for k in MINE])
if __name__ == '__main__':
    if len(sys.argv) > 1: append(sys.argv[1], sys.argv[2:] == ['suppose']); sys.exit()
    for k in MINE:
        assert all((k, i) in M and M[(k, i)][0] in G.OK | {'wait %d' % n for n in range(1, 17)} for _, i in READ)
        for _, i in READ:
            m = M[(k, i)][0]
            if m.startswith('wait '): assert G.five(lines(k)[int(m.split()[1])][0]) not in ('met', 'trimmed'), (k, i, m)
    L = {k: lines(k) for k in ('rows',) + MINE}; show = lambda s: s[0] + (f' {s[1]}/{s[2]}' if s[0] == 'in part' else '')
    print('line' + ''.join(k.rjust(16) for k in L)); [print(str(l).rjust(4) + ''.join(show(L[k][l]).rjust(16) for k in L)) for l in IDS]
    print('met, in part, trimmed, missed, open | readings met of 70 (of them only set a number), open, missed'); [print(k.rjust(8), tally(k)) for k in L]
    print('if the first sum of an electron holds:')
    for k in MINE: t, s = supposing(k); print(k.rjust(8), t, {l: show(x) for l, x in s.items() if x != L[k][l]})
    rows_met = {i for _, i in READ if M[('rows', i)][0] in MET}
    for k in MINE: print(k, 'rows meet and this order not, even then:', sorted(i for i in rows_met if M[(k, i)][0] not in MET and i not in IF_IT_HOLDS), '| met here and not on rows:', [i for _, i in READ if M[(k, i)][0] in MET and i not in rows_met])
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'marks-by-reading.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('line\treading\tkind\tmark\twhy\n'); [f.write('\t'.join([str(l), i, k, M[(k, i)][0], M[(k, i)][1]]) + '\n') for l, i in READ for k in MINE]
