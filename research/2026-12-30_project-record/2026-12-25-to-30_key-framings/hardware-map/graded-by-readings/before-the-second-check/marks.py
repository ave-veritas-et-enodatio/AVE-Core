#!/usr/bin/env python3
"""Marks for the 70 readings on seven kinds of vacuum, and the 112 boxes that follow from them. Second grading.

RULE.md (version 2) was written first. This file holds the judgments (one mark and one short reason for each reading on each kind),
turns them into the state of each line by rule R7, and compares them with the marks that stood before.
Run: python3 marks.py        writes marks-by-reading.tsv, lines.tsv and counts.tsv, prints the matrix and what moved
By a Claude, 2026-12-30. No person has checked it. The first grading and its check: before-the-check/ and
/mnt/project-files/independent-audit/meter-readings-and-grades-2026-12-30/CHECK.md
"""
import csv, os, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = ['smooth', 'ours', 'rows', 'flashes', 'readings', 'links', 'strings']
OK = {'itself', 'in', 'trim', 'open', 'fails'}          # and 'wait N'

with open(os.path.join(HERE, '..', 'measured', 'lines-as-measured.tsv'), encoding='utf-8') as f:
    TABLE = list(csv.DictReader(f, delimiter='\t'))
READ = [(int(r['line']), r['id']) for r in TABLE]
ONLY = {r['id'] for r in TABLE if r['only_sets'] == 'yes'}
IDS = collections.OrderedDict()
for l, i in READ:
    IDS.setdefault(l, []).append(i)

M = {}
def put(kind, line, mark, why, **one):
    """mark and reason for a whole line on a kind, and one=(mark, reason) for single readings"""
    for i in IDS[line]:
        M[(kind, i)] = one.pop(i, (mark, why))
    assert not one, (kind, line, one)

# ================================================================== smooth space: known physics
put('smooth', 1, 'in', 'no resistance is put in')
put('smooth', 2, 'in', 'light\'s law is put in, and 1/137 is a setting')
put('smooth', 3, 'in', 'the law is built alike for everybody who moves steadily')
STEP = 'a full turn of the phase is no turn, so charge comes in whole steps. Which particle carries how many is a told count'
KEEP = 'charge is kept, and nothing lighter carries any'
put('smooth', 4, 'in', STEP, loose_thirds=('itself', 'color holds them, and color is put in for line 12'), electron_life=('in', KEEP),
    proton_life=('itself', 'with these particles and forces there\'s nothing it could end in, and nobody put that in'))
put('smooth', 5, 'in', 'half a unit of turning is put in, and never two alike follows from it')
put('smooth', 6, 'in', 'one geometry for everything, so 1/137 is the same at every depth',
    no_drift=('in', 'a number that\'s told to stay'),
    dark_level=('trim', 'the known particles\' own noise is some 10^55 times the level that shows. One number cancels it, 55 digits (1205.3365)'))
MOVE = 'follows from line 3'
put('smooth', 7, 'itself', MOVE, electron_weight=('in', 'one number'))
put('smooth', 8, 'itself', 'a sum from the lines before')
put('smooth', 9, 'in', 'Einstein\'s law is put in')
put('smooth', 10, 'in', 'the whole has one state, told')
put('smooth', 11, 'in', 'the force is put on left halves only, with three numbers')
put('smooth', 12, 'in', 'color\'s law is put in, with one number',
    neutron_lopsided=('trim', 'the law allows a second number, an angle, and the quarks\' weights bring one, too. The two cancel to some 10 digits'))
put('smooth', 13, 'in', 'copies and their numbers are put in', muon_no_flash=('itself', 'neutrinos are so light that it hardly ever happens'))
put('smooth', 14, 'in', 'the law is written for three directions and time')

# ================================================================== our voxels: the design as it stands
put('ours', 1, 'open', 'nearly all of today\'s voxels came in since that light set out, and nobody has worked out how each comes in without touching it',
    lone_electron=('open', 'voxels that last hand nothing out, by rule (test 17, checked). Whether new ones come in where a trap stands isn\'t settled'))
put('ours', 2, 'in', 'two rules: one pace runs all of a voxel, and walls stand square or pull alike wherever they look (test 17, checked)',
    ohms=('in', 'how stiff a wall is, is a setting'),
    one_pace_colors=('in', 'long waves only. At 1e-31 m light of 1e12 eV falls behind by some 1e-26 (by hand), and 1.0e-17 is allowed'),
    light_weight=('in', 'a full turn of the phase is no turn'),
    light_not_turned=('in', 'no voxel is drawn with one hand'))
TOP = 'voxels that last have a state of rest, and their own noise gives light and electrons different top speeds. One setting makes them equal, 19 digits'
put('ours', 3, 'trim', TOP, turn_light_clock=('in', 'long waves of light run alike all ways, by the rules of line 2'),
    gravity_rest_2=('trim', 'the price on an uneven beat has to be nought, or gravity shows the state of rest. 9 digits (framing 73)'))
PROT = 'no proton has been shown there, because color hasn\'t been run'
put('ours', 4, 'wait 12', PROT, electron_life=('in', KEEP), loose_thirds=('wait 12', 'whether color holds them hasn\'t been run'))
put('ours', 5, 'in', 'on paper, with six rules and one number')
put('ours', 6, 'in', 'one pace runs all of a voxel, so everything shifts alike',
    no_drift=('in', 'every new voxel is told the same settings'),
    dark_level=('trim', 'light\'s noise is some 10^108 times the level that shows, for voxels 1e-31 m wide. One number cancels it. A foam doesn\'t do it by itself (test 17, checked)'))
put('ours', 7, 'itself', MOVE + ', whose trim is charged there',
    electron_weight=('trim', 'light\'s force feeds a voxel\'s size into it. One setting cancels that, 19 digits. A stack of stages would do without, and this design has none'),
    positron_weight=('in', 'the rules treat plus and minus alike'))
put('ours', 8, 'open', 'the magnet\'s first step comes out (checked). Nobody has done the further ones here, and one of them needs color',
    hydrogen_line=('wait 12', 'it hangs on how far a proton reaches'))
put('ours', 9, 'in', 'rules put in: one pace runs all of a voxel, and light slows by twice the offset',
    dragged_gyro=('in', 'the law is put in as Einstein\'s'), pulsar_loss=('in', 'the law is put in as Einstein\'s'),
    gravity_pace=('trim', 'how hard space is to bend against sliding sets the pace of gravity\'s waves. It\'s matched to light\'s, 15 digits'),
    gravity_two_waves=('in', 'one price on swelling, by hand (framing 73). How exactly it has to sit this reading doesn\'t say'))
put('ours', 10, 'in', 'the whole has one state, told. It\'s Grant\'s working assumption')
put('ours', 11, 'in', 'the 174 GeV and the force are put in',
    muon_life=('trim', 'heavy things feed a voxel\'s size into the 174 GeV. One setting cancels that, 26 digits'),
    ripple_weight=('in', 'a setting of the bias'),
    ripple_rate=('fails', 'this version, if the bias gives the partner halves their weight: one heavy pair of quarks more would make the ripple some eight times as often, and it\'s made as often as without them, to 6 percent'),
    no_twin=('open', 'the reading is for twins whose weight isn\'t the 174 GeV\'s, and these get theirs from there'))
put('ours', 12, 'open', PROT, bursts_low=('in', 'thirds in three colors come out at a seam (framing 32, checked), the push between them is put in'),
    bursts_high=('in', 'the same'), color_waves_push=('in', 'color\'s law is put in'))
NEU = 'neutrinos with left halves only fall under line 11'
put('ours', 13, 'trim', 'copies are put in, each weight with a trim of its own',
    muon_electron=('trim', 'copies are put in. Each weight takes a trim of its own, 16 digits here'),
    tau_electron=('trim', 'the same, 15 digits'), muon_no_flash=('in', 'nothing in the rules turns one copy into another'),
    light_neutrinos=('wait 11', NEU), swap_short=('wait 11', NEU), swap_long=('wait 11', NEU))
put('ours', 14, 'open', 'that voxels which swap neighbors stay laid out in three directions isn\'t shown. A wish for 14 neighbors and a price on crooked walls hold it for a while (own dice, checked)')

# ================================================================== neat rows: the grid that computers run, time treated like a fourth direction
put('rows', 1, 'wait 9', 'these rows don\'t grow. That\'s gravity\'s job, and it isn\'t there. How new rows would come in without touching that light is the next question',
    lone_electron=('in', 'rows that stay hand nothing out'))
put('rows', 2, 'in', 'light sits on the links, and a full turn of its phase is no turn. Long waves only', ohms=('in', 'a setting'),
    light_not_turned=('in', 'cubes look the same in a mirror'), ohms_near_mass=('wait 9', 'no gravity there'))
put('rows', 3, 'in', 'time is treated like the three directions, and that forbids two top speeds (1106.6346, page 2). What\'s left goes with the width squared, so rows have to be finer than some 1e-31 m (by hand)',
    gravity_rest_2=('wait 9', 'no gravity there'))
put('rows', 4, 'in', STEP, loose_thirds=('itself', 'color holds them, run by computer'), electron_life=('in', KEEP),
    proton_life=('itself', 'each step keeps the count of quarks, as long as line 11 isn\'t in'))
put('rows', 5, 'in', 'put on the net')
put('rows', 6, 'wait 9', 'gravity isn\'t there', no_drift=('in', 'rows that stay keep their settings'))
put('rows', 7, 'itself', MOVE,
    electron_weight=('in', 'one share, with 60 to 90 stages behind each place, or grips that reach past the neighbors (step 14, checked; 2503.07708). The stack only has to be deep enough. No reason is known for it'),
    positron_weight=('in', 'the rules treat plus and minus alike'))
put('rows', 8, 'itself', 'for waves long against the rows it\'s the same sum as on smooth space, to every order of the noise (hep-lat/9908013)')
put('rows', 9, 'open', 'waves of the right kind may turn up in one model, and its authors say that needs confirming',
    dragged_gyro=('open', 'missed if the links carry alike both ways, open if they lean, with three bills (step 11, checked)'))
put('rows', 10, 'in', 'the whole has one state, told')
put('rows', 11, 'open', 'a recipe since December 21, an estimate at the strengths we measure, and without the 174 GeV')
put('rows', 12, 'in', 'color\'s law is put on the links, and computers run it',
    proton_weight=('in', 'color\'s strength is a setting. With it a proton weighs right to 4 percent (0906.3599)'),
    proton_reach=('in', '0.820 +- 0.014 fm by computer (2309.07491), 1.5 errors from the reading'),
    pion_flashes=('in', '7.83 +- 0.58 eV by computer (1206.1375), some 8.3e-17 s'),
    neutron_lopsided=('in', 'the rules look the same in a mirror. Once line 11 is in, a trim comes back as on smooth space'))
put('rows', 13, 'in', 'copies are put in, each with a share of its own in the stack', muon_no_flash=('in', 'nothing in the rules turns one copy into another'),
    light_neutrinos=('wait 11', NEU), swap_short=('wait 11', NEU), swap_long=('wait 11', NEU))
put('rows', 14, 'wait 9', 'laid out in three directions from the start, but no gravity runs there',
    push_by_square=('in', 'the rows are laid out in three directions, and light runs there'))

# ================================================================== flashes: thrown at random into a space that's given
put('flashes', 1, 'open', 'no light and no electron lives there yet. Flashes that are really there would jolt whatever feels them one by one (by hand, checked), and nothing fixes how hard')
put('flashes', 2, 'open', 'light has only been written down there', ohms_near_mass=('wait 9', 'no gravity of its own there'))
put('flashes', 3, 'open', 'a throw picks no direction and no state of rest, and that\'s proven (gr-qc/0605006). But no light, no electron and no clock has been shown to run there')
put('flashes', 4, 'open', 'no force on an electron there yet')
put('flashes', 5, 'open', 'not at a single flash (by hand, checked). On the steps between flashes nobody has tried')
put('flashes', 6, 'open', 'no light and no gravity of its own there',
    dark_level=('open', 'the leftover has about the right size by itself, but it wobbles. The simplest wobbles fit the oldest light far worse than a steady level, by over 150 in chi squared, and by some 20 if they\'re held down back then (2307.13743)'))
put('flashes', 7, 'open', 'a wave without spin has weight there, an electron doesn\'t yet')
put('flashes', 8, 'open', 'most of the lines it needs are open')
put('flashes', 9, 'open', 'the law is there as an average if the flashes already look like space')
put('flashes', 10, 'open', 'the rule for chances with links isn\'t found yet')
put('flashes', 11, 'open', 'no force on an electron there at all')
put('flashes', 12, 'open', 'only written down')
put('flashes', 13, 'open', 'nobody has shown it')
put('flashes', 14, 'open', 'thrown over a space that\'s given, so the directions are told. But neither gravity\'s pull nor the push between charges has been shown there')

# ================================================================== only readings: the net of areas, with dust for its clock
put('readings', 1, 'open', 'light isn\'t shown there. Whether waves get from cell to cell is shown for gravity\'s only',
    lone_electron=('open', 'in one version matter loses a little energy to the grain of space (1711.05183)'))
put('readings', 2, 'open', 'nobody has light\'s long waves there. In some versions its pace hangs on its color')
put('readings', 3, 'open', 'disputed: a sum over nets doesn\'t get rid of a state of rest if each net fits large things badly for somebody')
put('readings', 4, 'wait 12', 'no proton there, because color hasn\'t been shown', electron_life=('in', KEEP))
put('readings', 5, 'in', 'an electron is the loose end of a line in the net, and it takes a simple rule')
put('readings', 6, 'wait 2', 'light isn\'t shown there', dark_level=('in', 'a number that\'s written into the law (2005.00883). What the noise of light and matter adds can\'t be asked until they run there'))
put('readings', 7, 'open', 'a weight can be written in. That an electron then moves as it should isn\'t shown')
put('readings', 8, 'open', 'most of the lines it needs are open')
put('readings', 9, 'open', 'built from gravity\'s law. Near a mass nobody has the long waves there',
    gravity_pace=('wait 2', 'long waves of gravity run at the pace that\'s written in as light\'s (2005.00883, page 23), but light itself isn\'t shown there'),
    gravity_two_waves=('in', 'exactly two sideways waves on one net of cubes, for long waves (2005.00883, page 23; 2002.00834)'))
put('readings', 10, 'in', 'the whole has one state, told')
put('readings', 11, 'open', 'one sum finds the twin, another sees it fade, with no light in it')
put('readings', 12, 'open', 'on paper such forces can follow from the electrons on the net')
put('readings', 13, 'open', 'copies and their weights can be written in. That they run isn\'t shown')
put('readings', 14, 'wait 9', 'nets that follow the law of steps give three directions nearly, on 100 to 280 points. How gravity thins out there isn\'t worked out',
    push_by_square=('wait 2', 'light isn\'t shown there'))

# ================================================================== links: the edge with two directions and time
put('links', 1, 'in', 'an ordinary quantum system at the edge, and that loses nothing. That its space pulls together is charged on line 6')
put('links', 2, 'in', 'forces like light live inside, put in with the edge', ohms=('in', 'a setting of the edge'),
    ohms_near_mass=('open', 'whether light\'s ohms stay the same near a mass nobody has shown'))
put('links', 3, 'in', 'somebody picks an edge that has the symmetry, and space takes it over')
put('links', 4, 'wait 12', 'charge has to come in whole steps there. But no proton has been shown, because no edge has color with our quarks', electron_life=('in', KEEP))
put('links', 5, 'in', 'put in', never_alike=('wait 11', 'half a unit of turning is put in. But each particle has a partner just as heavy, and nothing keeps an electron\'s partner out of a full shell'))
put('links', 6, 'in', 'inside, everything shares one geometry', no_drift=('in', 'the edge\'s numbers stay'),
    dark_level=('fails', 'this version: its empty space pulls together. The reading has the other sign'))
put('links', 7, 'itself', MOVE, electron_weight=('open', 'no edge with gravity has an electron of our weight. The one with weights by hand is about quarks and has no gravity (0706.3978)'))
put('links', 8, 'open', 'no edge has our electron, our charge and the pull between them side by side')
put('links', 9, 'in', 'Einstein\'s law follows for small ripples, once links count as areas inside. That rule is put in ("we are simply assuming", 1405.2933, page 7)',
    pulsar_loss=('open', 'no small ripple. That the rule gives the law in full is argued, and "we have not attempted to prove this rigorously" (1802.10103, page 22)'))
put('links', 10, 'in', 'told: an ordinary quantum system at an edge')
put('links', 11, 'open', 'one group has a force on left halves only, for plain fields. Nobody has it in quantum form, and nobody has worked out what makes the partners heavy')
put('links', 12, 'open', 'one version has it with the families put in, for plain fields')
put('links', 13, 'open', 'two copies of a quark have been worked out, on an edge without gravity (0706.3978)')
BIG = 'this version: the extra directions are as large as space\'s own bend (2509.25313, page 5), so gravity wouldn\'t fall with the square at any distance in reach'
put('links', 14, 'fails', BIG, push_by_square=('open', 'how the push between charges falls there hasn\'t been worked out for us'))

# ================================================================== strings: a rolled-up shape that brings our particles
put('strings', 1, 'in', 'built in. Growing space follows from its law of gravity, and what drives today\'s growth is charged on line 6')
STIFF = 'hangs on what holds the rolled-up directions stiff'
put('strings', 2, 'in', 'light is one of a string\'s notes', ohms=('in', 'a setting: the size and shape of the rolled-up directions'), ohms_near_mass=('wait 6', STIFF))
put('strings', 3, 'in', 'built in')
put('strings', 4, 'in', 'a version without loose parts of a charge is picked', electron_life=('in', KEEP),
    proton_life=('open', 'steps that end a proton "will in general be present", and its authors expect that they can be held down (1903.00009, page 4)'))
PART = 'each particle has a partner just as heavy, as far as anybody has worked it out'
put('strings', 5, 'in', 'comes with the kind of string that\'s used', never_alike=('wait 11', PART + ', and nothing keeps an electron\'s partner out of a full shell'))
put('strings', 6, 'open', 'nobody has shown what holds the rolled-up directions stiff, and 1/137 is their size and shape',
    dark_level=('open', 'whether our sign is possible at all is disputed'))
put('strings', 7, 'itself', MOVE, electron_weight=('in', 'two versions give it at some point of their settings, with the 174 GeV taken as given (2507.03076)'))
put('strings', 8, 'wait 11', PART + '. With such partners the magnet would be 2 and nothing more (hep-ph/9702342, page 2)', hydrogen_line=('wait 11', PART))
put('strings', 9, 'wait 6', 'waves of the rolled-up shape would pull, too, if nothing holds it stiff',
    dragged_gyro=('itself', 'a wave just like gravity\'s is among the notes, and Einstein\'s law with it'), gravity_pace=('itself', MOVE),
    gravity_two_waves=('itself', 'a wave just like gravity\'s is among the notes'))
put('strings', 10, 'in', 'the whole has one state, told')
put('strings', 11, 'open', 'the 174 GeV and their ripple haven\'t been shown, and what makes the partners heavy isn\'t worked out',
    one_sided=('in', 'versions with the right one-sided particles are picked'), no_second_w=('in', 'versions with just the known forces are picked'),
    no_twin=('in', 'two versions have no extra particles beside the partners ("no exotic fields", 2507.03076, page 1)'))
put('strings', 12, 'wait 11', PART + ', and nobody has worked color out with them', proton_weight=('in', 'color\'s strength is a setting'),
    color_waves_push=('in', 'color\'s force comes with the version'),
    bursts_low=('wait 11', PART + '. With such partners bursts would come half as often again'), bursts_high=('wait 11', PART + '. With such partners bursts would come half as often again'),
    neutron_lopsided=('open', 'the angle isn\'t worked out'))
put('strings', 13, 'open', 'neutrinos\' weights aren\'t worked out (2507.03076)', light_neutrinos=('in', 'three families by picking a flux and a shape'),
    muon_electron=('in', 'two versions give it at some point of their settings (2507.03076)'), tau_electron=('in', 'the same'),
    muon_no_flash=('wait 11', PART + ', and partners can turn one copy into another'))
put('strings', 14, 'in', 'nine directions go in, and six are rolled up small enough by choice, under 0.05 mm')

# ------------------------------------------------------------------ 15 and 16 start open (Grant's pick, R14)
for k in KINDS:
    put(k, 15, 'open', 'starts open on every kind')
    put(k, 16, 'open', 'starts open on every kind. The number can be told as a start, and nobody gets it out')
M[('smooth', 'galaxies_pull')] = ('open', 'starts open. With the matter that\'s seen the law falls short. With unseen stuff put in, computed galaxies follow one curve at a pull 2.5 times too strong')

# digits of the settings that are trimmed. A setting that several readings hang on stands once
DIGITS = [('smooth', 6, 'the vacuum\'s level', 55), ('smooth', 12, 'color\'s angle', 10),
          ('ours', 3, 'one top speed for light and electrons', 19), ('ours', 3, 'the price on an uneven beat', 9),
          ('ours', 6, 'the vacuum\'s level', 108), ('ours', 7, 'the electron\'s weight', 19), ('ours', 9, 'gravity\'s pace', 15),
          ('ours', 11, 'the 174 GeV', 26), ('ours', 13, 'the muon\'s weight', 16), ('ours', 13, 'the tau\'s weight', 15)]

def state(kind, line):
    """R7, in its order. Returns state, met, of, waits"""
    got = [M[(kind, i)][0] for i in IDS[line]]
    met = [g for g in got if g in ('itself', 'in', 'trim')]
    waits = sorted({int(g.split()[1]) for g in got if g.startswith('wait ')})
    if 'fails' in got: s = 'misses'
    elif not met: s = 'open'
    elif len(met) < len(got): s = 'in part'
    elif 'trim' in got: s = 'trimmed'
    elif 'in' in got: s = 'put in'
    else: s = 'comes out'
    return s, len(met), len(got), (waits if 'open' not in got else []), waits

OLD = {'comes out': 'itself', 'put in': 'in', 'trimmed': 'hand', 'in part': 'hand', 'open': 'open', 'misses': 'fails'}
FIVE = ['met', 'in part', 'trimmed', 'missed', 'open']
def five(s): return {'comes out': 'met', 'put in': 'met', 'misses': 'missed'}.get(s, s)

if __name__ == '__main__':
    for (k, i), (m, why) in M.items():
        assert m in OK or re.fullmatch(r'wait \d+', m), (k, i, m)
        assert why and '\t' not in why and '\u2014' not in why, (k, i)
    assert len(M) == len(READ) * len(KINDS) == 490, len(M)
    S = {(l, k): state(k, l) for l in IDS for k in KINDS}
    # a reading may only wait for a line that isn't met itself
    for (k, i), (m, _) in M.items():
        if m.startswith('wait '): assert five(S[(int(m.split()[1]), k)][0]) not in ('met', 'trimmed'), (k, i, m)
    # line 8 is a sum: where it's met, the readings it needs are met (R12, A1)
    NEED = {'magnet': 'ohms two_waves light_weight electrons_ahead light_ahead two_turns bursts_low bursts_high muon_electron tau_electron'.split(),
            'hydrogen_line': 'ohms two_waves electrons_ahead light_ahead atoms_neutral two_turns electron_weight proton_reach'.split()}
    for k in KINDS:
        for i, need in NEED.items():
            if M[(k, i)][0] in ('itself', 'in', 'trim'):
                for n in need: assert M[(k, n)][0] in ('itself', 'in', 'trim'), (k, i, n)
    # trims and digits belong together
    assert {(k, l) for k, l, _, _ in DIGITS} == {(k, l) for l in IDS for k in KINDS if any(M[(k, i)][0] == 'trim' for i in IDS[l])}
    with open(os.path.join(HERE, 'marks-by-reading.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('line\treading\tkind\tmark\tonly_sets\twhy\n')
        for l, i in READ:
            for k in KINDS:
                f.write('\t'.join([str(l), i, k, M[(k, i)][0], 'yes' if i in ONLY else '', M[(k, i)][1]]) + '\n')
    def load(name):
        return {(int(r['line']), r['kind']): r['mark'] for r in csv.DictReader(open(os.path.join(HERE, name), encoding='utf-8'), delimiter='\t')}
    before = load('cells-before.tsv'); first = load('before-the-check/lines.tsv')
    print('state of each line\nline ' + ''.join(k.rjust(17) for k in KINDS))
    def show(l, k):
        s, n, m, w, _ = S[(l, k)]
        return s + (f' {n}/{m}' if s == 'in part' else '') + (' w' + ','.join(map(str, w)) if w else '')
    for l in IDS: print(str(l).rjust(4) + ' ' + ''.join(show(l, k).rjust(17) for k in KINDS))
    with open(os.path.join(HERE, 'lines.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('line\tkind\tmark\tstate\tmet\tof\twaits_for\tdigits\tfirst_grading\tbefore\n')
        for (l, k), (s, n, m, w, allw) in S.items():
            dig = sum(d for kk, ll, _, d in DIGITS if (kk, ll) == (k, l))
            f.write('\t'.join(map(str, [l, k, OLD[s], s, n, m, ' '.join(map(str, allw)), dig or '', first[(l, k)], before.get((l, k), 'new')])) + '\n')
    print('\nfive numbers for each kind, no order. Open means that nobody has shown it either way. Few misses can mean few tries.')
    with open(os.path.join(HERE, 'counts.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        head = ['kind'] + FIVE + ['readings_met', 'of_them_only_set_a_number', 'readings_open', 'readings_missed', 'digits_trimmed']
        f.write('\t'.join(head) + '\n'); print('  '.join(h.rjust(9) for h in head[:6]), ' readings met (only set a number), open, missed; digits')
        for k in KINDS:
            c = collections.Counter(five(S[(l, k)][0]) for l in IDS)
            got = {i: M[(k, i)][0] for _, i in READ}
            met = [i for i, g in got.items() if g in ('itself', 'in', 'trim')]
            row = [k] + [c[x] for x in FIVE] + [len(met), len(ONLY & set(met)), sum(g == 'open' or g.startswith('wait') for g in got.values()), sum(g == 'fails' for g in got.values()), sum(d for kk, _, _, d in DIGITS if kk == k)]
            assert sum(row[1:6]) == 16
            f.write('\t'.join(map(str, row)) + '\n'); print('  '.join(str(x).rjust(9) for x in row[:6]), ' ', row[6], f'({row[7]}),', row[8], ',', row[9], ';', row[10])
    print('\nwhat the open readings of each kind wait for')
    for k in KINDS:
        c = collections.Counter(M[(k, i)][0] for _, i in READ if M[(k, i)][0].startswith('wait')); print(k.rjust(9), dict(c))
    new = {x: OLD[s[0]] for x, s in S.items()}
    mv = [(l, k, before[(l, k)], S[(l, k)][0]) for (l, k) in new if (l, k) in before and before[(l, k)] != new[(l, k)]]
    print('\nin the old five words, moved against the map as it stood until 7:40 on December 30:', len(mv), 'of 98 (%d of the 91 on lines 1 to 13, %d of 7 on line 14)'%(sum(m[0]<14 for m in mv),sum(m[0]>=14 for m in mv)))
    for x in mv: print('  line', x[0], x[1] + ':', x[2], '->', x[3])
    mv = [(l, k, first[(l, k)], S[(l, k)][0]) for (l, k) in new if first[(l, k)] != new[(l, k)]]
    print('\nmoved against the first grading (8:31):', len(mv), 'of 112')
    for x in mv: print('  line', x[0], x[1] + ':', x[2], '->', x[3])
