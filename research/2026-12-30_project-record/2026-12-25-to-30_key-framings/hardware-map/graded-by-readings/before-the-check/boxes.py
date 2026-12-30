#!/usr/bin/env python3
"""Writes ../cells.tsv (112 boxes) from the marks in lines.tsv and the reasons below.
Columns: line, kind, mark, reason, source (as before), then before, rests_on, borrowed. By a Claude, 2026-12-30."""
import csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = ['smooth', 'ours', 'rows', 'flashes', 'readings', 'links', 'strings']
B = {}
def box(line, kind, reason, source, rests='', borrowed=''):
    B[(line, kind)] = (reason, source, rests, borrowed)
ALL = "all of it. It's known physics' own law"

# 1
box(1, 'smooth', "No resistance is put in", "datasheet, the spec", "", ALL)
box(1, 'ours', "Lasting voxels lose nothing and hand nothing out, by rule, so a lone electron's reading is met. The two readings of the oldest light are open: while space grew 1,100 times nearly all of today's voxels came in, and nobody has worked out how each comes in without touching that light. The energy of their noise is a bill for every kind and moves no mark", "test 17, checked; framing 14", "That voxels last and that new ones come in is Grant's working assumption. A lead by hand, not checked: a voxel that's born slowly against its own beat would be silent", "nothing. That nothing gets lost is told")
box(1, 'rows', "Rows that stay lose nothing. How new rows come in as space grows without touching the oldest light, nobody has worked out", "Claude's reading", "That the rows last", "nothing. That nothing gets lost is told")
box(1, 'flashes', "Flashes that are really there jolt whatever feels them one by one, so energy comes from nowhere (by hand, checked). Nothing fixes how hard, so it's set by hand until neither a lone electron nor the colors of the oldest light show it. The electron allows 4.0e-9 eV a second at most, 6.4e-28 J (by hand, from how rarely one jumped)", "electron-on-flashes/result.md; arXiv 2208.06519, 0810.5591", "That the flashes are really there. A sum over all throws takes the jolts away, and nobody has its rule (line 10)", "a hopper's law")
box(1, 'readings', "Whether waves get from cell to cell at all is shown in a simplified version only, and in one version matter loses a little energy to the grain of space", "arXiv 2112.03992, 1711.05183", "", "")
box(1, 'links', "The best-worked case is an ordinary quantum system at its edge, and that loses nothing. Its space doesn't grow the way ours does, and that's charged on line 6", "textbook", "The best-worked case", "the quantum rule")
box(1, 'strings', "Built in. Growing space is charged on line 6", "textbook", "", "the quantum rule")
# 2
box(2, 'smooth', "One number, 1/137", "datasheet, the spec", "", ALL)
box(2, 'ours', "On paper, with two rules: one pace runs all of a voxel, and walls stand square or pull alike wherever they look. Long waves only: at 1e-31 m light of 1e12 eV falls behind by some 1e-26 (by hand), and 8e-18 is allowed", "test 17, checked", "That light is a phase between voxels, and that a full turn of it is no turn", "light's law, cut into walls")
box(2, 'rows', "Light's two waves, at one pace for long waves. Short ones fall behind, by up to 36 percent along a row (the check's sum). How the ohms do near a mass can't be asked without gravity (line 9)", "arXiv cond-mat/0305401 (the two polarizations as the check read them); arXiv 2011.10658 for light with electrons, ground states only", "That a full turn of the phase is no turn", "light's law, cut into links")
box(2, 'flashes', "A plain wave from far off keeps its beat on paper. Light itself has only been written down", "arXiv 1009.3058, 0807.2066", "", "light's law")
box(2, 'readings', "Nobody has light's long waves there. In some versions light's pace hangs on its color. Measurements leave little room for that where it grows with the color, and much where it grows with the square", "arXiv 2501.09370; 2402.06009 (read by the check)", "", "light's law")
box(2, 'links', "Forces like light live inside the best-worked case", "arXiv 1810.05337", "The best-worked case", "the edge's own law, which is picked")
box(2, 'strings', "Light is one of a string's notes, and 1/137 is a setting: the size and shape of the rolled-up directions", "textbook", "", "the string's own law")
# 3
box(3, 'smooth', "The law is built alike for everybody who moves steadily", "datasheet, the spec", "", ALL)
box(3, 'ours', "Parts that last have a state of rest, because they can be counted. No meter has seen one, so here it hides by hand: behind the voxel's size, and behind equal top speeds for light, electrons and gravity, set to 15 to 21 digits. Light's own force feeds the grain into those speeds, so they don't stay equal by themselves", "count worked by hand (first-pass.md), checked 2026-12-28; close in print: arXiv 1504.06070, gr-qc/0605006 for random points; gr-qc/0403053; test 10", "That voxels last. A state of rest is no strike by itself, only one that shows", "the electron's law behind the limits on size")
box(3, 'rows', "The same, and the rows point somewhere, too. Cubes that stand still have to be finer than some 3.7e-31 m (test 11), and 0.1 to 0.9 Planck lengths if the hardest cosmic ray was iron. Rows with 24 equal grips get by with 5.4e-30 m, but no rule tried lets an electron live on them. Equal top speeds are set by hand, or for slow plain waves by a voxel that holds on to its last beat as to a neighbor. For an electron that works on cubes only", "framings 65 and 71 (checked); test 11 (not checked); arXiv 1210.1847, gr-qc/0403053", "That the rows last. A state of rest is no strike by itself, only one that shows", "the electron's law behind the limits on size")
box(3, 'flashes', "Flashes thrown at random into a flat space show no state of rest, whatever runs there (the proof in print is for that case, and what makes them lie so is owed on line 9). With walls between them that only holds inside a sum over all the ways they could fall", "gr-qc/0605006, framing 58", "That whatever runs there feels nothing but the throw", "the flat space they're thrown into")
box(3, 'readings', "On paper everybody reads the same steps at any speed. That's disputed: a sum over nets doesn't get rid of a state of rest if each net fits large things badly for some observers. For light it isn't settled, either", "gr-qc/0205108; gr-qc/0604040 (an argument, no proof); arXiv 2501.09370", "", "")
box(3, 'links', "In the best-worked case somebody picks an edge that has the symmetry, and space takes it over. The version with electron-like waves picks a direction in time at every point", "textbook; arXiv 2111.05556", "The best-worked case", "the edge's symmetry")
box(3, 'strings', "Built in", "textbook", "", "the string's own law")
# 4
box(4, 'smooth', "A full turn of the phase is no turn. That a proton and an electron match is one family's charges in balance", "datasheet, the spec", "", ALL)
box(4, 'ours', "The same rule. That a proton's steps match an electron's is a told count. Whether a loose third stays locked up hangs on color (line 12)", "datasheet, the spec; the check of 2026-12-30, ask 6", "", "the rule for light's phase")
box(4, 'rows', "The same rule. That a proton's steps match an electron's is a told count", "arXiv 2011.10658; the check of 2026-12-30, ask 6", "", "the rule for light's phase")
box(4, 'flashes', "Nobody has shown it. There's no force on an electron there yet", "arXiv 2306.04800", "", "")
box(4, 'readings', "Once light's field is kept as loops, charge comes in whole steps. That follows from the same rule as elsewhere, that a full turn of the phase is no turn. How big a step is stays free", "arXiv hep-th/9703177", "", "the rule for light's phase")
box(4, 'links', "In the best-worked case charge has to come in whole steps, and every whole charge has to exist. Which particle carries how many is picked with the particles", "arXiv 1810.05337", "The best-worked case", "nothing for the steps")
box(4, 'strings', "Put in by picking a version without loose parts of a charge. Many versions have them, and then they have to be heavy. In the quadrillion below none is light, as far as the check could see", "arXiv 0910.3697 (abstract); 1903.00009", "", "")
# 5
box(5, 'smooth', "The half unit is put in, and never two alike follows", "datasheet, the spec", "", ALL)
box(5, 'ours', "On paper, with six rules and one number", "datasheet, the spec", "Four plain on/off switches at each corner, and a sign rule beside them", "the electron's half unit")
box(5, 'rows', "Put on the net, or out of plain parts that follow Levin and Wen's rule", "arXiv cond-mat/0407140", "The quantum rule with one state for the whole net", "the half unit where it's put on the net, nothing by Levin and Wen's road but the quantum rule")
box(5, 'flashes', "Not at a single flash (by hand, checked): a fixed number of switches for half a unit of turning asks for a state of rest, and a random throw has none to give. On the steps from flash to flash nobody has tried. Ideas in print are unfinished, one has chances under zero", "electron-on-flashes/result.md; arXiv gr-qc/0605006, 2306.04800, 1305.0443", "A fixed number of switches at each flash", "")
box(5, 'readings', "An electron is the loose end of a line in the net, and it takes a simple rule", "arXiv gr-qc/9401011, 1012.4719", "", "the half unit")
box(5, 'links', "Put in. In one version electron-like waves are what the links are made of", "arXiv 1409.2568", "", "the half unit")
box(5, 'strings', "Half units of turning come with the kind of string that's used", "textbook", "", "the string's own law")
# 6
box(6, 'smooth', "For charge yes, and 1/137 is the same at every depth of gravity. For dark energy's level one number is trimmed by hand against light's noise", "datasheet, the spec", "", ALL)
box(6, 'ours', "The same. A foam doesn't do it by itself", "test 17, checked", "That gravity reads only changes is Grant's working assumption", "Einstein's law for what the level does")
box(6, 'rows', "Both readings are gravity's, and gravity isn't there yet (line 9)", "", "", "")
box(6, 'flashes', "The leftover has about the right size by itself, but it wobbles, and its middle is put at zero", "arXiv 0710.1675, 2307.13743", "", "Einstein's law for the growth of space")
box(6, 'readings', "One number, set so that it fits what's seen", "arXiv 2101.07527", "", "Einstein's law")
box(6, 'links', "This version fails: the best-worked one has the wrong sign, its empty space pulls together, and the reading says that ours pushes apart. The kind isn't out. Only toys have our sign so far, and five ways around are open (step 10, checked 2026-12-29 01:34 UTC)", "Physics 15, 107; PRL essay 2025; links-up-close/result.md", "The best-worked version. Tried against it: five ways to our sign, each open", "Einstein's law for what the level does")
box(6, 'strings', "Whether our sign is possible at all is disputed. The same dispute is about what holds the rolled-up directions stiff. If nothing did, 1/137 would move with the Sun's pull, and a second pull beside gravity would have shown", "arXiv 1808.09440, 2212.06086; hep-th/0611039", "", "Einstein's law")
# 7
box(7, 'smooth', "One number", "datasheet, the spec", "", ALL)
box(7, 'ours', "The same number, trimmed to 19 digits. A stack of stages would do without the trim, but this design has none, and nobody knows what would build it (step 14, checked 2026-12-29 20:01 UTC)", "datasheet, the spec", "Voxels 1e-31 m wide, and a net that doesn't keep left and right halves apart", "the electron's law")
box(7, 'rows', "With a stack of some 60 to 90 stages behind each place, and one share for the electron's weight, an electron stays light without a trim. With light's force and color only, and no reason known for the stages. Each further weight is one more setting. Without the stack a lone electron's weight has to be trimmed to 19 digits, because no plain rule on a net can hold just one light (2508.19329)", "metamaterials/result.md (in the folder of that thread); independent-audit/metamaterials-2026-12-29/CHECK.md; arXiv 2508.19329; the stack as computers use it: hep-lat 0705.2340 (not opened here)", "The stack. No reason is known for it", "the electron's law")
box(7, 'flashes', "A wave without spin has weight: on the average exact in two directions, in four only when flashes lie dense against the wave. An electron doesn't yet", "arXiv 2306.04800, 1010.5514, 2307.08864", "", "a wave's law, averaged")
box(7, 'readings', "A weight can be written in. Nothing is named that keeps the size of the parts out of it, and that an electron then moves as it should isn't shown", "arXiv gr-qc/9705019 (abstract); pages-for-each-kind/result.md", "That light's force feeds the size of the parts into a weight, as on rows and ours (by likeness, nobody has worked it out there)", "the electron's law")
box(7, 'links', "Put in. In the best-worked case a weight is as large as two sheets are held apart, and that's given by hand. Each particle there has a partner just as heavy, and none has been seen", "arXiv 0706.3978", "The best-worked case, with few such particles beside the rest", "")
box(7, 'strings', "A weight acts as it should, because line 3 is built in. Nobody has got the measured weights out. In single versions the couplings behind them can be computed by now", "arXiv 2402.01615", "", "the string's own law")
# 8
box(8, 'smooth', "Calculated from lines 2, 4, 5 and 7 (the magnet's 2 comes from the half unit). The magnet agrees to about 1 part in a trillion, and its thirteenth digit waits for two readings of 1/137 to agree", "datasheet, the spec; arXiv 2209.13084", "", ALL)
box(8, 'ours', "The magnet's first step comes out (checked), and nobody has done the further ones here. Hydrogen hangs on line 7, which is trimmed by hand", "datasheet, the spec", "Waves long against a voxel", "the sum is known physics' own")
box(8, 'rows', "For waves long against the rows it's the same sum as on smooth space. The electron's magnet has been calculated on a grid, within some 15 percent at each of the first three steps. Hydrogen hasn't been looked up", "arXiv 2103.10106", "Waves long against the rows, and the trim of line 3", "the sum is known physics' own")
box(8, 'flashes', "Can't be asked yet, because there's no force on an electron there", "electron-on-flashes/result.md", "", "")
box(8, 'readings', "Hangs on lines 2 and 7, and we found nobody who has it", "pages-for-each-kind/result.md", "", "")
box(8, 'links', "An atom inside matches the edge's books for a whole class of edges, but the pull is put in from inside, and no edge holds our electron", "arXiv 2207.00606; pages-for-each-kind/result.md", "", "")
box(8, 'strings', "For long waves a string is an ordinary particle, so this follows once lines 2 and 7 are right. No version has both", "arXiv 2612.12480; pages-for-each-kind/result.md", "Waves long against a string", "the sum is known physics' own")
# 9
box(9, 'smooth', "Einstein's law, put in", "datasheet, the spec", "", ALL)
box(9, 'ours', "On paper, with rules put in, and the pace of its waves set by hand to 15 digits. Einstein's law is told whole. Out of lasting parts with readings of their own and one shared clock it can't come exactly (Marolf). No meter asks for exactly, but to the digits measured we found nobody who has it either", "datasheet, the spec; arXiv 1409.2509; gravity-from-parts/result.md", "Parts that last. Tried: a law that only nearly holds is not forbidden (step 6, checked)", "Einstein's law")
box(9, 'rows', "Waves of the right kind may turn up in one model, and its authors say that needs confirming. With links that carry alike both ways the reading of the gyroscope is missed. With links that lean it's open with three bills (step 11, checked 2026-12-29 07:30 UTC). Nobody has the law, not even to the digits measured", "arXiv 0907.1203, 1409.2509, 1105.3456, 1209.4503; old-work/result.md", "The gyroscope counts only if the settings of the rows stand still. Settings that swing in step can drag light along, and by the check's sum they'd skew its pace far too much", "")
box(9, 'flashes', "The law is there as an average, if the flashes already look like space. That they do so by themselves is shown in part", "arXiv 2405.14059", "", "Einstein's law, as a count of flashes")
box(9, 'readings', "Built from gravity's law. Whether it comes back for long waves is shown for weak fields in one model, so gravity's two waves and their pace are met there, and the five readings near a mass are open", "arXiv 1812.02110", "Weak fields in empty space", "Einstein's law is what was cut into steps")
box(9, 'links', "Einstein's law follows from how linked the parts are, for small ripples and to second order for one class of edges, in an empty space that pulls together. For our kind of empty space only where space and a balance are put in (step 10). A close call between by itself and put in", "arXiv 1312.7856, 1705.03026, 1505.04753; links-up-close/result.md", "An edge whose links count as areas inside, which is picked. The wrong sign is charged on line 6", "the quantum rule. Einstein's law isn't told")
box(9, 'strings', "A wave just like gravity's is among a string's notes. Nobody put it in. It brings company, waves of the rolled-up shape that would pull, too. That they're held stiff is charged on line 6", "arXiv 0708.1917; hep-th/0611039", "That something holds the rolled-up directions (line 6)", "the string's own law. Einstein's isn't told")
# 10
box(10, 'smooth', "The whole has one state. That's told", "datasheet, the spec", "", "the quantum rule")
box(10, 'ours', "The same, told. It's Grant's working assumption", "framing 10", "Parts with a state of their own that only talk to neighbors reach 2, and 2.075 was read. That holds unless something between them outruns light some 5 million times, or everything is fixed beforehand", "the quantum rule")
box(10, 'rows', "The same, told", "", "as for ours", "the quantum rule")
box(10, 'flashes', "The rule for chances with links isn't found yet", "arXiv 1903.11544", "", "")
box(10, 'readings', "The same, told", "", "", "the quantum rule")
box(10, 'links', "The same, told. Its best case is an ordinary quantum system at an edge, so the whole has one state from the start", "arXiv 1005.3035; local-bulk/result.md", "", "the quantum rule")
box(10, 'strings', "The same, told", "textbook", "", "the quantum rule")
# 11
box(11, 'smooth', "Three numbers", "datasheet, the spec", "", ALL)
box(11, 'ours', "This version fails, if the bias gives the partner halves their weight. Each left half brings a partner right half that the W grips, too. The bias can give it 360 GeV at most (657 by the loosest sum). One like that would have been seen up to 1220 GeV, and one heavy pair of such quarks would make the ripple of the 174 GeV some nine times as often (textbook), where it's made just as often as without them, to 6 percent. The kind is open: for nets without neat rows there is one recipe, for light's sort of force only, with one step a conjecture, and nobody has let its parts swap neighbors", "scorecard; ../left-halves/result.md; arXiv 2601.04304, 2411.07143, 1209.1101; PDG 2026, Higgs review; twins/", "The design as it stands, and the bias as the only thing that gives the partners weight. Tried against it: partners bound into something heavy, partners on the far side of a slab, a label kept exactly. Three ways in print, none finished in three directions", "the weak force's law")
box(11, 'rows', "Open, and ahead of the other kinds with parts: a recipe with a running clock for color, the weak force and hypercharge, without the Higgs, so the 174 GeV are missing. Proven is that the unwanted twins stay heavy, at a force of 10^-424 and a reach of 8 x 10^44 steps. The practical version is an estimate. On a plain net with short links and waves that don't grip each other each left half brings a right one. With forces that's been got round in one direction of space. With time as a row, too, one construction is proven for all cases without net magnetic flux", "Nielsen-Ninomiya; arXiv 2612.33953, 2503.07708, 0709.3658, 2601.04304; ../left-halves/result.md", "The proof holds for regular nets with short links and waves that don't grip each other", "the weak force's law")
box(11, 'flashes', "Nobody has shown it, no force on an electron there at all", "", "", "")
box(11, 'readings', "One sum finds the twin again, another sees it fade, with no light in it. On nets at random the twin fades for a lone electron and comes back once light is on (flat, by computer)", "arXiv 1507.01232, 2205.12208, hep-lat/9307011", "", "")
box(11, 'links', "One group gets a force on left halves only, with eight kinds of three families each put in, and only for plain fields. Its smallest size picks a direction in time at every point, so it hasn't got line 3. Since July 2026 it claims forces of the weak force's sort in full quantum form, without left halves", "arXiv 1409.2568, 2607.08488, 2111.05556", "", "")
box(11, 'strings', "In part. At least a quadrillion versions have the right one-sided particles, and the 174 GeV haven't been shown there, so how long a muon lasts and how heavy the W and the Z are is open. By the same rule rows have to wait for them", "arXiv 1903.00009", "", "")
# 12
box(12, 'smooth', "One number. The law allows a second one, an angle, and that's measured close to nought", "datasheet, the spec", "", ALL)
box(12, 'ours', "The thirds and two of the eight waves come out at a seam. The rest is put in, and nobody has run color on this design, so a proton's weight and reach are open", "framing 32, checked", "", "color's law for the other six waves")
box(12, 'rows', "Computers run it. The neutron's lead over the proton comes out, with color and light", "arXiv 1406.4088", "", "color's law, cut into links")
box(12, 'flashes', "Only written down", "arXiv 0807.2066", "", "color's law")
box(12, 'readings', "On paper such forces can follow from the electrons on the net", "arXiv 1012.4719", "", "")
box(12, 'links', "In one version, with the families put in and for plain fields only", "arXiv 1409.2568", "", "")
box(12, 'strings', "In the versions with the right one-sided particles", "arXiv 1903.00009 (Scientific American)", "", "")
# 13
box(13, 'smooth', "19 numbers", "datasheet, the spec", "", ALL)
box(13, 'ours', "Copies can be put in, one more set of switches at each corner for each kind of particle, and each weight takes a trim of its own. That they run isn't shown, and nothing in our picture asks for them. Neutrinos with left halves only fall under line 11", "scorecard, framing 31; razor/result.md", "The same trim as on line 7", "the weights")
box(13, 'rows', "Copies are put in, up to about 16 light kinds of quark, each with a share of its own in the stack. Neutrinos with left halves only fall under line 11", "textbook", "The stack of line 7", "the weights")
box(13, 'flashes', "Nobody has shown it", "", "", "")
box(13, 'readings', "Copies and their weights can be written in. Nothing is named that keeps the size of the parts out of them, and that they run isn't shown", "arXiv gr-qc/9705019 (abstract); pages-for-each-kind/result.md", "The same likeness as on line 7. By the letter of the rule put in would be just as fair", "the weights")
box(13, 'links', "In the best-worked case two copies with weights that differ are worked out, and any difference can be chosen by hand. Neutrinos with left halves only fall under line 11, and so does the Z that counts the families", "arXiv 0706.3978", "The best-worked case, with few such particles beside the rest. It was open until 2026-12-30, because we knew no version that has copies beside lines 9 and 10. This one has", "the weights")
box(13, 'strings', "Three families by picking a flux and a shape for the rolled-up directions. The weights are open, and the readings ask for them, too", "arXiv 1903.00009", "", "")
# 14
box(14, 'smooth', "Its law is written for three directions and time. Nothing in it picks three", "textbook; gr-qc/9702052 gives a reason why observers find three (orbits and atoms), no mechanism", "", ALL)
box(14, 'ours', "Four voxels at each corner make it three-dimensional at each corner, and that isn't enough. Left to swap neighbors for free it crumples into a ball. It stays laid out for a while if each voxel wants some 14 neighbors, and longer if crooked walls cost something, too (own dice, up to 8,192 voxels, checked at 13:13 UTC on December 28). That any setting holds it for good isn't shown, so open would be just as fair. A rule in time that nothing splits off does it in print for equal blocks, as a whole history", "three-directions/result.md and scripts/nets_out.txt; hep-lat/9712011; hep-th/0505154; 1307.5469", "Voxels with nothing behind them, whose neighbors swap", "nothing")
box(14, 'rows', "The rows are laid out in three directions from the start, and they keep their neighbors. For whatever runs there", "by construction", "That the rows keep their neighbors", "nothing. It's told")
box(14, 'flashes', "In the versions on the map the flashes are scattered over a space that's given. Left to themselves most of them lie in three layers and are no space at all, and what's in print to weigh that down takes the number of directions as an input", "arXiv 2405.14059, 2209.00327", "", "the space they're thrown into")
box(14, 'readings', "Six links to a point give three directions nearly, on 100 to 280 points. Another model falls apart into cubes. One reads the number of directions off a state that has it already", "arXiv 1901.09870, 1506.07588, 2512.17676, 1606.08444", "", "")
box(14, 'links', "Two directions are put in on the edge, and the third comes out as depth. But the versions with Einstein's gravity bring more directions along, nearly always as large as space's own bend, and then gravity wouldn't fall with the square at any distance in reach. Versions without them have another gravity. Small ones are proposed and disputed", "arXiv 2509.25313, hep-th/0210114, 1606.08444", "By the best-worked version alone it would fail, as on line 6. In part, because the third direction does come out", "the edge's directions")
box(14, 'strings', "Nine directions go in, and six are rolled up by choice, small enough that gravity still falls with the square down to 0.05 mm. In one matrix model three of nine begin to grow, with two extra terms (April 2026)", "arXiv 2604.19836", "That something holds them small (line 6)", "")
# 15
NOB = "Starts open on every kind. We know nobody who gets it out here, and unseen stuff can be put in as on smooth space"
box(15, 'smooth', "Starts open on every kind. With its 26 numbers and the matter that's seen the law falls short. With unseen stuff put in, computed galaxies do follow one curve, but at a pull 2.5 times too strong", "arXiv 1609.05917, 1610.07663", "That the unseen stuff is slow and dark", ALL)
box(15, 'ours', "Starts open on every kind. Nothing in the design asks for it. AVE-Core has a rule for galaxies, and it doesn't give the Bullet Cluster's lens (that review has been checked by nobody)", "bullet-cluster-review/README.md", "", "")
box(15, 'rows', NOB, "", "", "")
box(15, 'flashes', NOB, "", "", "")
box(15, 'readings', NOB, "", "", "")
box(15, 'links', "Starts open on every kind. One proposal in print gets such a pull from links in a space that pushes apart. We haven't read it for this map yet", "arXiv 1611.02269 (not opened here)", "", "")
box(15, 'strings', NOB, "", "", "")
# 16
TOLD = "Starts open on every kind. The number can be told as a start, and we know nobody who gets it out here"
box(16, 'smooth', "Starts open on every kind. The number can be told as a start. Known physics' own way of making it falls far short: the two hands of matter differ too little, and the 174 GeV came on too smoothly", "arXiv 2508.09989", "That both were made alike at the start", ALL)
for k in KINDS[1:]:
    box(16, k, TOLD, "", "", "")

if __name__ == '__main__':
    rows = list(csv.DictReader(open(os.path.join(HERE, 'lines.tsv'), encoding='utf-8'), delimiter='\t'))
    assert len(rows) == 112 == len(B), (len(rows), len(B))
    with open(os.path.join(HERE, '..', 'cells.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('line\tkind\tmark\treason\tsource\tbefore\trests_on\tborrowed\n')
        for r in rows:
            reason, source, rests, borrowed = B[(int(r['line']), r['kind'])]
            for t in (reason, source, rests, borrowed): assert '\t' not in t and '\n' not in t and '\u2014' not in t
            if r['mark'] == 'fails': assert rests and 'Tried' in rests and reason.startswith('This version fails')
            f.write('\t'.join([r['line'], r['kind'], r['mark'], reason, source, r['before'], rests, borrowed]) + '\n')
    print('112 boxes written')
