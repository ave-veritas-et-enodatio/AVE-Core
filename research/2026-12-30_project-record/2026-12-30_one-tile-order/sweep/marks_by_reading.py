"""The two orders without repeats, graded by the map's rule: 70 meter readings, five marks, 16 lines
(`key-framings/hardware-map/graded-by-readings/RULE.md`, version 2 of 2026-12-30 as the audit thread settled it at 18:06 UTC). The rule is checked by another Claude.
The marks are mine, and the audit thread has checked them (`independent-audit/one-tile-new-parts-2026-12-30/CHECK.md`, 19:44 UTC): 13 readings met before its check of an
electron on these orders, 26 since. No person has.
'shaped' = the order that one shape forces in space, on the version whose links feel the shape (the kinds of contact differ in strength, a contact and its
mirror contact don't: that's told, and the marks lean on it). If no link feels it, these are neat rows and the marks are theirs. 'ico' = icosahedral order from one kind of part, with one even stuff
filling all the room (a wall's capacitor is its area over the distance between the two middles).
An electron: a stack of stages behind each part leaves one, in bulk. That was a first sum of mine (scripts/after_electron.py), a lead by R5, so what is read on an electron had to
wait for line 7. The check did it again with programs of its own. So of the fifteen that waited eight are met with rules put in, and five by one setting of 19 digits. A flash for
its weight and pairs from a flash still need light and an electron tied together, and nobody has done that on these orders. If somebody does, it's 28.
As drawn both would miss the gyroscope in orbit (5.2 errors), because the links carry alike both ways, as rows with such links would. Nobody has tried leaning links here, so it's open, as on rows.
Nothing in the map's folder is written to. Run: python3 marks_by_reading.py            prints both, beside neat rows, and writes ../out/marks-by-reading.tsv
     python3 marks_by_reading.py FOLDER     adds both to a private copy of the map's five tables, for the sweep"""
import sys, os, collections; sys.dont_write_bytecode = True
MAPDIR = '/mnt/project-files/key-framings/hardware-map/graded-by-readings'; sys.path.insert(0, MAPDIR)
import marks as G
put, IDS, READ, M, KEEP = G.put, G.IDS, G.READ, G.M, G.KEEP
CHECK = 'independent-audit/one-tile-new-parts-2026-12-30'
EL = 'a stack of stages leaves one electron in bulk (scripts/after_electron.py, checked in ' + CHECK + '), as long as a contact and its mirror contact are equally strong'
PACE = EL + ". Its top speed evens out in bulk, and one setting makes it light's, 19 digits"; TIED = "light and an electron tied together: nobody has done that on these orders"
NOG = "gravity isn't there"; NOC = "no proton there, because nobody has run color on links that feel the order"
def both(line, mark, why, **one):
    for k in ('shaped', 'ico'): put(k, line, mark, why, **{i: v for i, v in one.items()})
OLD = "these parts don't grow. That's gravity's job, and it isn't there"; LONE = ('in', 'parts that stay hand nothing out, and ' + EL + ". The stages' own noise isn't worked out")
put('shaped', 1, 'wait 9', OLD + '. A single new part finds no place to go in; the one growth step the order knows splits every part into eight at once', lone_electron=LONE)
put('ico', 1, 'wait 9', OLD + '. New parts by local growth leave line faults (arXiv 1604.02479)', lone_electron=LONE)
LC = "a capacitor on each wall and a coil on each edge, both told. Worked out here for long waves, checked by another Claude (independent-audit/one-tile-order-2026-12-30)"
put('shaped', 2, 'in', LC, ohms=('in', 'a setting'), one_pace_colors=('in', 'long waves only. At 1e-31 m light of 1e12 eV falls behind by some 1e-26, and 1.0e-17 is allowed'), light_weight=('in', 'a full turn of the phase is no turn'),
    light_not_turned=('in', "every filling has one hand, but a contact and its mirror contact are told to be equally strong, and a link feels only its own wall. Else the difference has to be trimmed to some 16 digits"), ohms_near_mass=('wait 9', NOG))
put('ico', 2, 'in', LC, ohms=('in', 'a setting'), light_weight=('in', 'a full turn of the phase is no turn'), light_not_turned=('in', 'the order looks the same in a mirror'), ohms_near_mass=('wait 9', NOG))
put('shaped', 3, 'trim', PACE, turn_light_clock=('in', "long waves run alike all ways, because the shape turns the parts. What's left falls fourfold with each doubling"), gravity_rest_2=('wait 9', NOG))
put('ico', 3, 'trim', PACE, turn_light_clock=('in', "long waves run alike all ways by symmetry, and with one even stuff filling all the room a slide doesn't spoil it. With all links alike a slide takes a trim of 18 digits here, and of 32 by the X-ray angles of far blazars"), gravity_rest_2=('wait 9', NOG))
both(4, 'wait 12', NOC, electron_life=('in', KEEP + ', and ' + EL))
ALIKE = ('in', 'the sign rule is put on the net, and ' + EL)
put('shaped', 5, 'in', 'half a unit of turning is put on the net. The parts lie on cubes, so the loops for the sign rule are those of rows', never_alike=ALIKE)
put('ico', 5, 'in', 'half a unit of turning is put on the net. The spin rule along each link works on points strewn at random, where others ran quarks with it (hep-lat/0602021)', never_alike=ALIKE)
both(6, 'wait 9', NOG, no_drift=('in', 'parts that stay keep their settings'))
both(7, 'open', TIED, electron_weight=('in', 'one share, with 66 to 70 stages behind each place at 1e-31 m. Each leaves 0.523 to 0.540 of the weight (the check), against 0.50 on cubes. ' + EL),
     positron_weight=('in', 'the rules treat plus and minus alike, and ' + EL))
both(8, 'open', 'hangs on light tied to the electron (line 7) and on color (line 12)')
both(9, 'open', "nobody has looked for gravity's waves there", dragged_gyro=('open', "missed as drawn, by 5.2 errors, because the links carry alike both ways, as on rows with such links. An order can't flow without breaking, so links that lean are the one way left, and nobody has tried them here"))
both(10, 'in', 'the whole has one state, told')
both(11, 'open', "nobody has shown it. Losing the repeats cures no twin: worked here for the plain hop, eight light halves on cubes and some 475 in icosahedral order")
put('shaped', 12, 'open', 'nobody has run color on links that feel the order. Two searches found no one')
put('ico', 12, 'open', 'nobody has run color on such an order. On random points it has been run with the same rule for the walls, and there a plain half got a large weight of its own (hep-lat/0602021). A stack was not tried')
COPY = ('in', 'copies can be told, each with a share of its own in the stack, and ' + EL); NU = 'neutrinos with left halves only fall under line 11'
both(13, 'wait 11', NU, muon_electron=COPY, tau_electron=COPY, muon_no_flash=('in', 'nothing in the order turns one copy into another, and ' + EL))
both(14, 'wait 9', "three directions go in with the shape, but no gravity runs there", push_by_square=('in', 'laid out in three directions, and the push falls with the square over long distances (the sweep\'s light bench; for unlike links by the evenness of the bulk)'))
both(15, 'open', 'starts open on every kind'); both(16, 'open', 'starts open on every kind')
MINE = ('shaped', 'ico'); MET = ('itself', 'in', 'trim')
def lines(k): return {l: G.state(k, l) for l in IDS}
def tally(k):
    c = collections.Counter(G.five(s[0]) for s in lines(k).values()); got = [M[(k, i)][0] for _, i in READ]; met = [i for _, i in READ if M[(k, i)][0] in MET]
    return [c[x] for x in G.FIVE] + [len(met), len(G.ONLY & set(met)), sum(g == 'open' or g.startswith('wait') for g in got), sum(g == 'fails' for g in got)]
# one short reason for each line, for the form that the sweep reads. They go into a private copy only
ONE = ' A stack of stages leaves one electron (first sum here, checked)'
WHY = {
 1: ("A lone electron is left in peace, because parts that stay hand nothing out." + ONE + ". These parts don't grow, so the oldest light waits for line 9",)*2,
 2: ("Light's two waves at one pace, from a capacitor on each wall and a coil on each edge. How the ohms do near a mass waits for line 9",)*2,
 3: ("Long waves run alike all ways, because the shape turns the parts." + ONE + ", and one setting of 19 digits makes its top speed light's. A state of rest in gravity waits for line 9", "Long waves run alike all ways by symmetry." + ONE + ", and one setting of 19 digits makes its top speed light's. A state of rest in gravity waits for line 9"),
 4: ("The same rule on each link, a full turn of the phase is no turn." + ONE + ". No proton there yet, that waits for line 12",)*2,
 5: ("Half a unit of turning is put on the net, and so is the sign rule." + ONE,)*2,
 6: ("1/137 stays put, because parts that stay keep their settings. The other two are gravity's and wait for line 9",)*2,
 7: ("One share, with some 70 stages behind each place." + ONE + ", as long as a contact and its mirror contact are equally strong. A flash for its weight and pairs from a flash are open, because nobody has tied light to it there",)*2,
 8: ("Hangs on light tied to the electron (line 7) and on color (line 12)",)*2,
 9: ("Nobody has looked for gravity's waves there. As drawn, with links that carry alike both ways, both would miss the gyroscope. An order can't flow, so leaning links are the one way left, and nobody has tried them here",)*2,
 10: ("The same, told",)*2, 11: ("Nobody has shown it. Losing the repeats cures no twin",)*2, 12: ("Nobody has run color on links that feel the order",)*2,
 13: ("Copies are put in, each with a share of its own in the stack. Neutrinos with left halves only wait for line 11",)*2,
 14: ("Three directions go in with the shape, and the push between charges falls right. How gravity falls waits for line 9", "Three directions go in with the order, and the push between charges falls right. How gravity falls waits for line 9"),
 15: ("Starts open on every kind",)*2, 16: ("Starts open on every kind",)*2}
OPEN = ('open', 'open', "Open on the map: nobody has shown it on this kind, so nobody can say where it sits")
LB = {1: ('part', 'put in', "Each part and link loses nothing. These parts don't grow, and for new ones as space grows nobody has a rule"), 4: ('part', 'put in', 'The same rule, on each link'), 7: ('bulk', 'half', 'The motion grows out of steps along the links. The stages behind each place are told, and with them the weight stays small'), 13: ('part', 'put in', 'Copies at each place'),
      2: ('bulk', 'comes out', "From walls and seams, as for rows. The evenness comes out in bulk, though no part has it"), 3: ('bulk', 'half', "Directions are hidden by the order. An electron's top speed is set by one number"),
      5: ('bulk', 'comes out', 'With a sign rule for loops, picked out of two'), 6: ('part', 'put in', 'Each link keeps its settings'),
      10: ('whole', 'put in', 'The same'), 14: ('bulk', 'put in', 'Three directions come with the shape')}
def append(folder):
    """adds both orders to a private copy of the map's tables, in the map's own columns"""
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
    if len(sys.argv) > 1: append(sys.argv[1]); sys.exit()
    for k in MINE:
        assert all((k, i) in M and M[(k, i)][0] in G.OK | {'wait %d' % n for n in range(1, 17)} for _, i in READ)
        for _, i in READ:
            m = M[(k, i)][0]
            if m.startswith('wait '): assert G.five(lines(k)[int(m.split()[1])][0]) not in ('met', 'trimmed'), (k, i, m)
    L = {k: lines(k) for k in ('rows',) + MINE}; show = lambda s: s[0] + (f' {s[1]}/{s[2]}' if s[0] == 'in part' else '')
    print('line' + ''.join(k.rjust(16) for k in L)); [print(str(l).rjust(4) + ''.join(show(L[k][l]).rjust(16) for k in L)) for l in IDS]
    print('met, in part, trimmed, missed, open | readings met of 70 (of them only set a number), open, missed'); [print(k.rjust(8), tally(k)) for k in L]
    rows_met = {i for _, i in READ if M[('rows', i)][0] in MET}
    for k in MINE: print(k, 'rows meet and this order not:', sorted(i for i in rows_met if M[(k, i)][0] not in MET), '| met here and not on rows:', [i for _, i in READ if M[(k, i)][0] in MET and i not in rows_met])
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out', 'marks-by-reading.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('line\treading\tkind\tmark\twhy\n'); [f.write('\t'.join([str(l), i, k, M[(k, i)][0], M[(k, i)][1]]) + '\n') for l, i in READ for k in MINE]
