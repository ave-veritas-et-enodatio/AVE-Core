#!/usr/bin/env python3
"""Marks for the 59 readings (56 until 16:31Z) on seven kinds of vacuum, and the 112 boxes that follow from them.

RULE.md was written first. This file holds the judgments (one mark and one short reason for each reading on each kind),
turns them into marks for the lines by rule R3, and compares them with the marks that stood before.
Run: python3 marks.py        writes marks-by-reading.tsv and lines.tsv, prints the matrix and what moved
By a Claude, 2026-12-30. No person has checked it.
"""
import csv, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = ['smooth', 'ours', 'rows', 'flashes', 'readings', 'links', 'strings']
OK = {'itself', 'in', 'hand', 'open', 'fails'}

with open(os.path.join(HERE, '..', 'measured', 'lines-as-measured.tsv'), encoding='utf-8') as f:
    READ = [(int(r['line']), r['id']) for r in csv.DictReader(f, delimiter='\t')]
IDS = collections.OrderedDict()
for l, i in READ:
    IDS.setdefault(l, []).append(i)

M = {}
def put(kind, line, mark, why, **one):
    """mark and reason for a whole line on a kind, and one=(mark, reason) for single readings"""
    for i in IDS[line]:
        M[(kind, i)] = one.pop(i, (mark, why))
    assert not one, (kind, line, one)

# ------------------------------------------------------------------ 1 nothing gets lost
put('smooth', 1, 'in', 'no resistance is put in')
GROW = 'lasting parts lose nothing, but nearly all of today\'s parts came in since that light set out, and nobody has worked out how each comes in without touching it'
STAY = 'lasting parts hand nothing out, by rule. Whether new ones also come in where a trap stands isn\'t settled'
put('ours', 1, 'open', GROW, lone_electron=('in', STAY + ' (test 17, checked)'))
put('rows', 1, 'open', GROW, lone_electron=('in', STAY))
put('flashes', 1, 'hand', 'flashes jolt whatever feels them one by one. How hard is set by hand until it doesn\'t show',
    old_light_lost=('line 2', 'whether a grain of light can get lost there asks for a law for light'))
put('readings', 1, 'open', 'whether waves get from cell to cell is shown in a simplified version only')
put('links', 1, 'in', 'an ordinary quantum system at the edge, and that loses nothing. Its space doesn\'t grow as ours does, charged on line 6')
put('strings', 1, 'in', 'built in. Growing space is charged on line 6')

# ------------------------------------------------------------------ 2 light at 377 ohms
put('smooth', 2, 'in', 'light\'s law is put in, and 1/137 is a setting')
put('ours', 2, 'in', 'two rules: one pace runs all of a voxel, and walls stand square or pull alike wherever they look (test 17, checked)',
    ohms=('in', 'how stiff a wall is, is a setting'),
    one_pace_colors=('in', 'long waves only. At 1e-31 m light of 1e12 eV falls behind by some 1e-26 (by hand), and 8e-18 is allowed'),
    light_weight=('in', 'a full turn of the phase is no turn'))
put('rows', 2, 'in', 'light sits on the links, and a full turn of its phase is no turn. Long waves only',
    ohms=('in', 'a setting'), ohms_near_mass=('line 9', 'no gravity there'))
put('flashes', 2, 'open', 'light has only been written down there', ohms_near_mass=('line 9', 'no gravity of its own there'))
put('readings', 2, 'open', 'nobody has light\'s long waves there. In some versions its pace hangs on its color')
put('links', 2, 'in', 'forces like light live inside the best-worked case')
put('strings', 2, 'in', 'light is one of a string\'s notes', ohms=('in', 'a setting: the size and shape of the rolled-up directions'))

# ------------------------------------------------------------------ 3 nobody can tell who's at rest
put('smooth', 3, 'in', 'the law is built alike for everybody who moves steadily')
TRIM = 'lasting parts have a state of rest. It hides behind the size of the parts and behind equal top speeds, set by hand to 18 to 21 digits'
put('ours', 3, 'hand', TRIM, turn_light_clock=('in', 'long waves of light run alike all ways, by the rules of line 2'),
    top_speeds=('hand', 'light and electrons get one top speed by hand, to 19 digits'),
    gravity_rest_2=('hand', 'the terms that would show it in gravity are set to nought by hand'))
put('rows', 3, 'hand', TRIM, turn_light_clock=('in', 'long waves of light run alike all ways on cubes'),
    top_speeds=('hand', 'light and electrons get one top speed by hand, to 19 digits'),
    gravity_rest_2=('line 9', 'no gravity there'))
put('flashes', 3, 'itself', 'a random throw picks no direction and no state of rest, for whatever runs there and feels nothing else')
put('readings', 3, 'open', 'disputed: a sum over nets doesn\'t get rid of a state of rest if each net fits large things badly for somebody')
put('links', 3, 'in', 'somebody picks an edge that has the symmetry, and space takes it over')
put('strings', 3, 'in', 'built in')

# ------------------------------------------------------------------ 4 whole charge
STEP = 'a full turn of the phase is no turn, so charge comes in whole steps. Which particle carries how many is a told count'
KEEP = 'charge is kept, and nothing lighter carries any'
put('smooth', 4, 'in', STEP, loose_thirds=('itself', 'color holds them, and color is put in for line 12'), electron_life=('in', KEEP))
put('ours', 4, 'in', STEP, loose_thirds=('line 12', 'whether color holds them hasn\'t been run'), electron_life=('in', KEEP))
put('rows', 4, 'in', STEP, loose_thirds=('itself', 'color holds them, run by computer'), electron_life=('in', KEEP))
put('flashes', 4, 'open', 'no force on an electron there yet')
put('readings', 4, 'in', STEP, loose_thirds=('line 12', 'no color there yet'), electron_life=('in', KEEP))
put('links', 4, 'itself', 'in the best-worked case charge has to come in whole steps. Which particle carries how many is picked with the particles',
    loose_thirds=('line 12', 'no color with our quarks there'), electron_life=('itself', KEEP))
put('strings', 4, 'in', 'a version without loose parts of a charge is picked', electron_life=('in', KEEP))

# ------------------------------------------------------------------ 5 two turns, never two alike
put('smooth', 5, 'in', 'half a unit of turning is put in, and never two alike follows from it')
put('ours', 5, 'in', 'on paper, with six rules and one number')
put('rows', 5, 'in', 'put on the net, or out of plain parts that follow Levin and Wen\'s rule')
put('flashes', 5, 'open', 'not at a single flash (by hand, checked). On the steps between flashes nobody has tried')
put('readings', 5, 'in', 'an electron is the loose end of a line in the net, and it takes a simple rule')
put('links', 5, 'in', 'put in')
put('strings', 5, 'in', 'comes with the kind of string that\'s used')

# ------------------------------------------------------------------ 6 reads only differences
put('smooth', 6, 'in', 'one geometry for everything, so 1/137 is the same at every depth',
    dark_level=('hand', 'one number, turned by hand against light\'s noise until only 5e-10 J/m3 are left'))
put('ours', 6, 'in', 'one pace runs all of a voxel, so everything shifts alike',
    dark_level=('hand', 'the same trim. A foam doesn\'t do it by itself (test 17, checked)'))
put('rows', 6, 'line 9', 'both readings are gravity\'s, and it isn\'t there')
put('flashes', 6, 'line 9', 'no gravity of its own there',
    dark_level=('hand', 'the leftover has about the right size by itself, but it wobbles, and its middle is put at nought'))
put('readings', 6, 'open', 'asks for the long waves of line 9', dark_level=('hand', 'one number, set so that it fits'))
put('links', 6, 'in', 'inside, everything shares one geometry',
    dark_level=('fails', 'this version: empty space pulls together in the best-worked case. The reading has the other sign'))
put('strings', 6, 'open', '1/137 is the size and shape of the rolled-up directions, and what holds them stiff belongs to the same dispute',
    dark_level=('open', 'whether our sign is possible at all is disputed'))

# ------------------------------------------------------------------ 7 weight and motion
MOVE = 'follows from line 3'
put('smooth', 7, 'in', 'one number', flash_for_weight=('itself', MOVE))
put('ours', 7, 'hand', 'one number, trimmed to 19 digits. A stack of stages would do without the trim, and this design has none',
    flash_for_weight=('itself', MOVE + ', whose trim is charged there'))
put('rows', 7, 'in', 'one share, with a stack of 60 to 90 stages behind each place that keeps it small without a trim (step 14, checked)',
    flash_for_weight=('itself', MOVE + ', whose trim is charged there'))
put('flashes', 7, 'open', 'a wave without spin has weight there, an electron doesn\'t yet')
put('readings', 7, 'hand', 'a weight can be written in, and nothing is named that keeps the size of the parts out of it (C3)',
    flash_for_weight=('open', 'that it then moves as it should isn\'t shown'))
put('links', 7, 'in', 'in the best-worked case a weight is given by hand, as far apart as two sheets are put', flash_for_weight=('itself', MOVE))
put('strings', 7, 'open', 'no version has the measured weight', flash_for_weight=('itself', MOVE))

# ------------------------------------------------------------------ 8 hydrogen and the magnet (a sum)
put('smooth', 8, 'itself', 'a sum from lines 2, 4, 5 and 7')
put('ours', 8, 'hand', 'hangs on line 7, which is trimmed by hand',
    magnet=('open', 'the first step comes out (checked). Nobody has done the further ones here'))
put('rows', 8, 'itself', 'for waves long against the rows it\'s the same sum. Hydrogen hasn\'t been looked up',
    magnet=('itself', 'the same sum. By computer so far three steps, each within some 15 percent'))
put('flashes', 8, 'open', 'lines 2, 4, 5 and 7 are open')
put('readings', 8, 'open', 'line 2 is open')
put('links', 8, 'open', 'no edge has our electron, our charge and the pull between them side by side')
put('strings', 8, 'hand', 'hangs on line 7', magnet=('itself', 'for long waves a string is an ordinary particle, so it\'s the same sum'))

# ------------------------------------------------------------------ 9 gravity
put('smooth', 9, 'in', 'Einstein\'s law is put in')
put('ours', 9, 'in', 'rules put in: one pace runs all of a voxel, and light slows by twice the offset',
    dragged_gyro=('in', 'the law is put in as Einstein\'s'), pulsar_loss=('in', 'the law is put in as Einstein\'s'),
    gravity_pace=('hand', 'the pace of its waves is set by hand to 15 digits'),
    gravity_two_waves=('hand', 'one price for swelling and one for an uneven beat, both by hand (framing 73)'))
put('rows', 9, 'open', 'waves of the right kind may turn up in one model, and its authors say that needs confirming',
    dragged_gyro=('open', 'missed if the links carry alike both ways, open if they lean, with three bills (step 11, checked)'))
put('flashes', 9, 'open', 'the law is there as an average if the flashes already look like space')
put('readings', 9, 'open', 'built from gravity\'s law. For strong fields and near a mass nobody has the long waves',
    gravity_pace=('in', 'weak waves come back in one model'), gravity_two_waves=('in', 'weak waves come back in one model'))
put('links', 9, 'itself', 'follows from how linked the parts are, for small ripples, and to second order for one class of edges. In an empty space that pulls together, charged on line 6')
put('strings', 9, 'itself', 'a wave just like gravity\'s is among the notes. Its company, waves of the rolled-up shape, has to be held stiff, charged on line 6')

# ------------------------------------------------------------------ 10 linked electrons
put('smooth', 10, 'in', 'the whole has one state, told')
put('ours', 10, 'in', 'the same, told. It\'s Grant\'s working assumption')
put('rows', 10, 'in', 'the same, told')
put('flashes', 10, 'open', 'the rule for chances with links isn\'t found yet')
put('readings', 10, 'in', 'the same, told')
put('links', 10, 'in', 'the same, told: an ordinary quantum system at an edge')
put('strings', 10, 'in', 'the same, told')

# ------------------------------------------------------------------ 11 the weak force grips left halves
put('smooth', 11, 'in', 'the force is put on left halves only, with three numbers')
put('ours', 11, 'in', 'the 174 GeV and the force are put in',
    ripple_weight=('in', 'a setting of the bias'),
    ripple_rate=('fails', 'this version, if the bias gives the partner halves their weight: one heavy pair of quarks more would make the ripple some nine times as often'),
    no_twin=('fails', 'this version, if the bias gives the partner halves their weight: 360 GeV at most, 657 by the loosest sum, and a twin that the W grips would have to weigh over 1220'))
put('rows', 11, 'open', 'a recipe since December 21, an estimate at the strengths we measure, and without the 174 GeV')
put('flashes', 11, 'open', 'no force on an electron there at all')
put('readings', 11, 'open', 'one sum finds the twin, another sees it fade, with no light in it')
put('links', 11, 'open', 'one group has a force on left halves only, for plain fields. Nobody has it in quantum form')
put('strings', 11, 'open', 'the 174 GeV and their ripple haven\'t been shown',
    one_sided=('in', 'at least a quadrillion versions have the right one-sided particles'),
    no_twin=('open', 'whether pairs of heavy twins come along isn\'t settled for these versions'),
    no_second_w=('in', 'versions with just the known forces are picked'))

# ------------------------------------------------------------------ 12 color
put('smooth', 12, 'in', 'color\'s law is put in, with one number')
put('ours', 12, 'in', 'three kinds of thirds and two of the eight waves come out at a seam, the rest is put in',
    proton_weight=('open', 'color hasn\'t been run on this design'), proton_reach=('open', 'color hasn\'t been run on this design'))
put('rows', 12, 'in', 'computers run color on neat rows')
put('flashes', 12, 'open', 'only written down')
put('readings', 12, 'open', 'on paper such forces can follow from the electrons on the net')
put('links', 12, 'open', 'one version has it with the families put in, for plain fields')
put('strings', 12, 'in', 'the versions of line 11 have it, and its strength is a setting')

# ------------------------------------------------------------------ 13 three families
NEU = 'neutrinos with left halves only fall under line 11'
put('smooth', 13, 'in', 'copies and their numbers are put in')
put('ours', 13, 'hand', 'copies can be put in, each weight with a trim of its own. That they run isn\'t shown',
    light_neutrinos=('line 11', NEU), swap_short=('line 11', NEU), swap_long=('line 11', NEU))
put('rows', 13, 'in', 'copies are put in, each with a share of its own',
    light_neutrinos=('line 11', NEU), swap_short=('line 11', NEU), swap_long=('line 11', NEU))
put('flashes', 13, 'open', 'nobody has shown it')
put('readings', 13, 'hand', 'copies and their weights can be written in, and nothing is named that keeps the size of the parts out of them (C3)',
    light_neutrinos=('line 11', NEU), swap_short=('line 11', NEU), swap_long=('line 11', NEU))
put('links', 13, 'in', 'in the best-worked case two copies with weights that differ are worked out, and any difference can be chosen by hand',
    light_neutrinos=('line 11', NEU), swap_short=('line 11', NEU), swap_long=('line 11', NEU))
put('strings', 13, 'open', 'no version has the measured weights', light_neutrinos=('in', 'three families by picking a flux and a shape'))

# ------------------------------------------------------------------ 14 three directions
put('smooth', 14, 'in', 'the law is written for three directions and time')
put('ours', 14, 'hand', 'four voxels at each corner aren\'t enough. A wish for 14 neighbors and a price on crooked walls hold it for a while (own dice, checked)')
put('rows', 14, 'in', 'laid out in three directions from the start, for whatever runs there')
put('flashes', 14, 'in', 'scattered over a space that\'s given, for whatever runs there')
put('readings', 14, 'hand', 'six links to a point give three directions nearly, on 100 to 280 points',
    directions_near=('open', 'gravity\'s fall at short range hasn\'t been worked out there'))
put('links', 14, 'in', 'two directions are put in on the edge, and the third comes out as depth',
    directions_near=('open', 'versions with Einstein\'s gravity bring more directions along, nearly always as large as space\'s own bend, so gravity wouldn\'t fall with the square. Versions without them have another gravity. Small ones are proposed and disputed'))
put('strings', 14, 'hand', 'nine directions go in, and six are rolled up by choice, small enough not to show')

# ------------------------------------------------------------------ 15 and 16 start open (Grant's pick)
for k in KINDS:
    put(k, 15, 'open', 'starts open on every kind')
    put(k, 16, 'open', 'starts open on every kind. The number can be told as a start, and nobody gets it out')
M[('smooth', 'galaxies_pull')] = ('open', 'starts open. With the matter that\'s seen the law falls short. With unseen stuff put in, computed galaxies follow one curve at a pull 2.5 times too strong')

def line_mark(kind, line):
    got = [M[(kind, i)][0] for i in IDS[line]]
    real = [g for g in got if not g.startswith('line ')]
    if not real: return 'open'
    if 'fails' in real: return 'fails'
    if all(g == 'open' for g in real): return 'open'
    if 'open' in real or 'hand' in real: return 'hand'
    if 'in' in real: return 'in'
    return 'itself'

if __name__ == '__main__':
    for (k, i), (m, why) in M.items():
        assert m in OK or m.startswith('line '), (k, i, m)
        assert why, (k, i)
    assert len(M) == len(READ) * len(KINDS) == 413, len(M)
    with open(os.path.join(HERE, 'marks-by-reading.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('line\treading\tkind\tmark\twhy\n')
        for l, i in READ:
            for k in KINDS:
                f.write('\t'.join([str(l), i, k, *M[(k, i)]]) + '\n')
    old = {}
    for r in csv.DictReader(open(os.path.join(HERE, 'cells-before.tsv'), encoding='utf-8'), delimiter='\t'):
        old[(int(r['line']), r['kind'])] = r['mark']
    moved = []
    print('line ' + ''.join(k.rjust(10) for k in KINDS))
    new = {}
    for l in IDS:
        for k in KINDS:
            new[(l, k)] = line_mark(k, l)
            if (l, k) in old and old[(l, k)] != new[(l, k)]: moved.append((l, k, old[(l, k)], new[(l, k)]))
        print(str(l).rjust(4) + ' ' + ''.join(new[(l, k)].rjust(10) for k in KINDS))
    with open(os.path.join(HERE, 'lines.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('line\tkind\tmark\tbefore\n')
        for (l, k), m in new.items(): f.write(f"{l}\t{k}\t{m}\t{old.get((l, k), 'new')}\n")
    print()
    for k in KINDS:
        c = collections.Counter(new[(l, k)] for l in IDS)
        run13 = sum(new[(l, k)] in ('itself', 'in') for l in IDS if l <= 13)
        run16 = sum(new[(l, k)] in ('itself', 'in') for l in IDS)
        was = sum(old[(l, k)] in ('itself', 'in') for l in range(1, 14))
        print(k.rjust(9), 'runs', run13, 'of 13 (was', str(was) + '),', run16, 'of 16;', dict(c))
    print('\nmoved among the 91 old boxes:', len(moved))
    for x in moved: print('  line', x[0], x[1] + ':', x[2], '->', x[3])
    c = collections.Counter(m if not m.startswith('line') else 'other line' for m, _ in M.values())
    print('\nmarks by reading:', dict(c))
