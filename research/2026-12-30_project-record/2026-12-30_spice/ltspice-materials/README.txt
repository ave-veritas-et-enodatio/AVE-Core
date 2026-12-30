LTSPICE CIRCUITS FOR EACH KIND OF VACUUM MATERIAL          30 December 2026, version 6
Guide with pictures, results and limits: https://claude.ai/artifact/BwaokKwNMejLimCkPaYKdL (tab "Materials")

START
1. Unzip everything into one folder and keep it together. The drawings use symbols of their own from this folder.
2. Open M0-one-voxel-drawn-open.asc and press Run. It is one voxel: a capacitor on each wall, a coil round each seam. Click the wire wy: one peak.
   Ctrl+L opens the log. pace should read 0.99589.
3. Then M1 to M6. To test another material, right-click the line .include material-rows.txt and change it. On M2 with rows, late1 should read 1.0128.
4. M7 and M7b are Kelvin's net of 1889 (balls, stiff bars, flywheels) and keep their own material file. M8 is a net that is only a list.
5. M9 draws a sink three times: with water, with a liquid without friction, with jelly. M9b asks what could stand behind one wall.
Each reading is held against the material's own formula, not against nature. The guide has a table that holds each material against nature.
Long light runs alike on rows, on our voxels and in uneven foam, to a few parts in a thousand at 20 voxels a wave. A held charge tells them apart (M6).

WHAT WAS AND WASN'T RUN
Every sheet was read back from its drawing and run in ngspice 42. Nothing here was run in LTspice yet.
ngspice skips the .meas and .step lines. check/meas.py works out every .meas line from ngspice's waves by the rules in LTspice's help, and they
agree with results-materials.tsv. The .step lines were not run as they stand: the scripts set the same values one by one.
ngspice also ran without the millionth of an ohm that every coil has for LTspice.
If a drawing gives trouble, open the .cir file of the same name in LTspice: it is the same circuit as text.

UNITS
Volts, amperes and ohms are the real ones. Seconds, henries, farads and joules are the real ones times SLOW = 1e39.
Hertz are the real ones divided by SLOW. The energy meters show real joules. Sheets M3, M4, M8, M9 and M9b have units of
their own and say so.
One voxel is 1e-31 m wide. That is a limit this project quotes, not a measurement. 471 ohm at one part is put in.

THE RULE FOR EVERY NET
Wall: C = eps x area / distance between the two voxels.   Seam: L = mu x area of the loop round it / length of the seam.
Nothing inside a voxel. That is known math (discrete Hodge star).
PUT IN: a coil round a seam feels the volts round it (Faraday's law), the shape of each net, 1e-31 m, 471 ohm, that neighboring coils don't feel
each other, that nothing sits inside a voxel.
COMES OUT: from the wiring alone, long light has exactly two sideways waves and no push-pull wave. With values by shape, long waves also run alike in
every direction, on nets whose walls stand square to the links.
An ideal one-to-one winding ties each coil to every wall round its seam: 12 a cube, 36 in one of our voxels.
Four ports are an exception: twelve small walls are left out, and the four big ones get 2.00 of a cube's farads where shape gives 1.50.

THE MATERIALS                                                                sheets it runs on      lumps   loss
smooth              no parts. Also stands for links laid on a space, strings  M1 M2 M3 M4 M5         no      no
rows                cubes                                                     M0 to M6, M2b          yes     no
ours                our foam, 14 walls a voxel (7 of its own, 12 seams)       M1 to M6               yes     no
flashes             light as on smooth space, an electron that gets jolts     M1 M2 M3 M4            no      no (jolts pay in)
swinging            light as the parts' own swinging (beads on free springs)  M1 M2 M3 M4            yes     no      OUT: a third wave
held                the same, but all springs pull and the far ends hold      M1 M2 M3 M4            yes     no      OUT for finite pushes
uneven              a foam of random voxels that stands still                 M1 M2 M3 M4 M6         yes     no      OUT if they lie by chance
stretch             a fixed number of parts that stretch                      M1 M2 M3 M4 M6         yes     no      OUT if settings stay put
t1-leaning          faster one way than the other (gyrators)                  M2 M3 M4 M6            yes     no
t2-pumped-ohms      walls and seams driven, ohms swing                        M2 M3 M4               yes     pump pays
t2-pumped-matched   walls and seams driven in step, ohms hold still           M2 M3 M4               yes     pump pays
t3-powered          supply and resistor by turns                              M2 M3 M4               yes     supply pays
t4-resonant         a coil across every wall: light gets a weight             M1 M2 M3 M4 M6         yes     no
t5-nonlinear        walls that hold more charge at high voltage               M2 M3 M4               yes     no
t6-hyperbolic       a coil across the walls that face one way                 M1 M2 M3 M4            yes     no
t7-handed           turns light's swing, alike at every beat (windings)       M2 M3 M4 M6            yes     no
t8-long-links       seams that also feel walls further out                    M1 M3 M4               yes     no
t9-graded           parts that grow towards the middle of the row             M2 M3 M4               yes     no
t11b-four-ports     four ports to a part (diamond)                            M1 M2 M3 M4 M6         yes     no
t12-leaky           a resistor across every wall                              M1 M2 M3 M4 M6         yes     burns
t13-never-repeats   long and short voxels, golden ratio                       M2 M3 M4 M6            yes     no
flywheels           Kelvin's net: balls, stiff bars, flywheels in the balls   M1 M7 M7b              yes     no
rooms.lib           links with nothing under them: only a list of neighbors   M8                     yes     no (a little, put in)
On M1 the files t1, t2, t3, t5, t7 and t9 give plain rows: their trick is not in that block. M5 needs no material.
NO FILE: only readings, because nobody knows the weights. Once known, one circuit could show the weighted mean (V(mix) on sheet M8).
t10 is rows again, t11 is sheet M5.

FILES
M0 to M9b .asc           the sheets               .cir    the same circuits as text
vac_*.asy                the symbols              medium.lib    the parts (windings, meters, bursts, growth, jolts, stages)
material-*.txt           one file for each material, with the same block names in all: CELL, ROW10, CHARGED (flywheels: only CELL)
rooms.lib                two rooms for sheet M8, written from bare lists of who is next to whom
holds.lib                gimbals that tip over and voxels that grip a stream, for sheet M9b
results-materials.tsv    all readings next to marks that were worked out without a circuit engine
check                    the scripts behind it. They need Python 3 with numpy and scipy, and ngspice:
                         python3 check/chk.py                              reads every drawing back
                         python3 check/mfinal.py 1   (then 2 to 7)         runs the sheets
                         python3 check/mtable.py                           writes results-materials.tsv
                         python3 check/loops.py                            looks for rings that LTspice would refuse
                         python3 check/meas.py                             works out the .meas lines by LTspice's rules
                         python3 check/shapes.py                           holds against their shapes: the walls and seams of sheet M1's cell (pace and
                                                                           ohms) and the capacitors of sheet M6's box, for ours, uneven and four ports.
                                                                           Then puts eight mistakes in on purpose and says whether it notices them
                         python3 check/rooms.py                            the two lists of sheet M8 with matrices, without a circuit
                         python3 check/flywheels.py                        Kelvin's net with matrices, without a circuit
                         python3 check/trim.py                             trims an uneven foam until a held charge costs the same everywhere
                         python3 check/held_far.py                         material-held at a finite push: when it runs away, which springs don't help, which do
                         python3 check/tied.py                             coils and capacitors both tied to their neighbors: no delay in any direction
                         python3 check/finer_sink.py                       sheet M9 cut finer: how the shares change when the squares get small
                         python3 check/must_move.py                        does light need something that moves? 10,000 random nets of each of three kinds
                         python3 check/wheels.py                           wheels at every wall: their kick, how fast they turn, how far light's noise spreads them
                         python3 check/stream_test.py                      if a magnet's lines were a stream: how fast at most, from Lodge's test of 1907
check/make               the scripts that wrote the sheets, symbols, library and material files

WHAT SHEET M2b SAYS
A row whose neighboring coils feel each other (+0.1, every coil divided by 1.2) loses nearly all of its delay, and its voxels are as wide as before.
So a delay alone doesn't measure a voxel. Nobody knows how strongly a voxel's neighbors feel each other, or with which sign. Coils alone can do this for
one direction only. Coils and capacitors both tied to their neighbors can do it for all (sums: check/tied.py).

WHAT SHEET M6 DOES NOT SAY
It gives the joules of a charge that something HOLDS on one voxel. An electron isn't held, pairs that come and go take those joules back, and no voxel
has a state of its own (paper, test 9 of the project's plan). No standard SPICE part does that. A single-electron box at half a step does it for one node;
missing are exclusion between nodes and two mirrored halves. So M6 compares nets and weighs no electron.

WHAT SHEETS M7 AND M7b SAY
Kelvin's net, with its flywheels moved from the bars into the balls (Larmor), carries two waves like light, at one pace if they are long, and no third wave
while the bars are stiff. A flywheel is a gyrator with a coil behind it, and pushes back like a capacitor. But not for ever: a field that stands still makes
its gimbals swing on and on, after a quarter turn the push is gone, and then it points the other way. Twice the field, half the time. How long that takes is
free, because light doesn't tell how heavy the parts are. A magnet's field can't stand for ever here either: it is a steady stream of balls, an uneven stream
pulls neighbors apart, and two balls joined through a third can't get further apart than two bars.

WHAT material-held.txt SAYS
Beads on free springs are out, because they carry a third wave. Kelvin had an idea in 1888: springs that all pull, so that the whole would shrink to nothing
if let go, and walls that hold it. Then the third wave has pace nought and two waves run like light. That is right for endlessly small pushes. A finite push
runs away: a gap that gets wider pulls less, and in a body N voxels wide a strain of some 20 / N^2 is enough, 2e-61 for a meter. Other springs whose pull
changes smoothly don't help, whatever their number and reach, as long as each joins two beads and a cell holds one bead. An extra pull that grows as the 1.5
power of the stretch helps some: broad pushes with strains of 0.3 then fall back, but layers crowded along a face diagonal still run away from about 0.3,
whatever the size. And light's own noise, which strains the springs far more than any field does, rounds that kink off, so the third wave gets a pace again
(check/held_far.py). So it isn't a way round yet.
What holds the walls has to pull with 1.5 times the beads' mass x light's pace squared, for each volume. The bench is linear and shows none of this.

FLOW OR STRAIN
Every wave here has its energy in two sorts of parts. In walls and seams light that runs has half in each, at once. Only trapped light takes turns. Calling
one strain and the other flow is a choice of drawing: a flywheel reads like a spring until it tips over. In any drawing, while nothing changes, a charge
alone fills one sort and a magnet alone the other. (For a net with one light and no way to make a one-pole magnet, parts that run backward alike, and no
current left from before.)
Walls and seams: a charge at rest is no drain, nothing runs and nobody pays. A magnet at rest runs, round in rings, without a drain, while its own current
is held.
A net of beads: the other way round, a charge's field is a stream of beads and a magnet's a twist. No volts or amps tell while both last. A scale would:
drains that swallow beads pull together, so like charges push apart there only if a charge has given the beads a push that they keep.
Something has to move, but not everything. Parts that only hold strain (capacitors) never ring, whatever resistors and ideal windings tie them, so they
carry no light (check/must_move.py). With coils one of light's two fields is a flow and the other can be a strain. With gyrators both may be strains, but
behind a gyrator something spins (in a loudspeaker's magnet the electrons) or a supply feeds it. For small signals, parts that nobody drives, and the rules
of ordinary circuits.
What lasts is something else. A current round a seam does while the magnet's own current is held, because a coil keeps no count of what has gone by. Balls
and beads drift away from their neighbors, so their stream ends, in rings too. A strain isn't free for ever either: leaky walls let it go.

WHAT SHEETS M9 AND M9b SAY
M9: water in a sink, a liquid without friction and jelly draw the same lines between a tap and a drain. The pump's bill tells water from the other two:
water costs something every second, they are paid once and give it back. The tap tells those two apart: the liquid keeps running out of it, the jelly moves
once. A magnet's lines close in rings, where there is no tap. These sheets can't tell a stream in a ring from a twist, but light could: it would run faster
with a real stream than against it. Lodge reported in 1907 that he saw less than 1/50 of a wave, which leaves at most 1.7 m a second at 1 tesla, for one
beam of green light (check/stream_test.py). In Kelvin's net a magnet's field is such a stream, of balls. So lines alone don't say that something flows. Cut
into 15 squares 47 % runs through the middle, in a smooth sheet it is 41 %, the same in all three (check/finer_sink.py).
M9b: what holds a charge's field on a wall for ever either stands still, or turns on the spot (two wheels that turn against each other), or streams without
any grip. The two wheels have to be alike and rigidly locked, and nobody has said by what. Kelvin's gimbals tip over. A stream that the voxels grip, even in
steps that let go again, is caught where the field is weak, and light would weigh something. Known physics in circuit words, with Planck's constant put in
on M9b.

WHAT SHEET M8 SAYS
Links with nothing under them have a circuit: one farad a link, one henry a ring of four links, no meters. The same parts ring at nine clean tones or at a
heap of unlike ones, and only the list of neighbors decides which. Nothing in this kind picks a list that looks like space.

WHAT IT IS
Consistency checks. The nets are known physics (light on a net) in coils and capacitors. Nothing here is a prediction.

NEW IN VERSION 6
No circuit, value or reading has changed. A last look by the other Claude corrected words: the springs with an extra pull (material-held.txt) help less than
version 5 said, what a scale would tell in a net of beads, and what light along a magnet's lines tests.

NEW IN VERSION 5
Another Claude checked sheets M9 and M9b. The readings and sums hold, and no circuit, value or reading has changed. Words corrected: running light is a
strain and a flow at once. The tap tells a liquid without friction from jelly, not the pump's bill. What makes like drains pull and like charges push. What
other springs do in material-held.txt. For light something has to move, but not everything. New scripts: must_move.py, wheels.py, stream_test.py.

NEW IN VERSION 4
Sheets M9 and M9b are new: what flows, what is strained, and what lasts without a pump. They answer a thought about the lines that dirt draws in a sink.
material-held.txt says now that a finite push runs away. Its minus coils have a little loss of the right sign, so that a .tran of its cell wouldn't grow. All
readings stay the same. Only sheet M1 uses those coils.
A second reading by another Claude corrected words: flow or strain, why a current lasts, what coupled coils can do (sheet M2b).

NEW IN VERSION 3
Sheet M2b (coils that feel each other), sheet M8 (links with nothing under them) and material-held.txt (springs that all pull) are new. The circuits and
values of all other sheets are the same.
Words corrected after another Claude checked version 1 and 2: what is put in and what comes out, how perfect a voxel has to be, whose net M7 is.
All sheets over time say .options plotwinsize=0. Without it LTspice thins the waves out before it measures them (M2's 1.0128 would read about 1.0137).
check/shapes.py also tests the ohms, both halves of a cell, and the box of sheet M6.

NEW IN VERSION 2
Please use this version. Two readout lines (.meas) of version 1 were wrong. The circuits and results-materials.tsv were right.
  M1 with smooth or flashes would have shown a pace of 0.499 instead of 1, and M0 turned to 1 1 0 or 1 1 1 a pace of 0.705 or 0.576 instead of
  0.998 or 0.999. They took the first change of sign, and the sign also changes where no wave runs by itself. Found by another Claude who checked them.
Sheets M5 and M6 run three beats round the one that counts, so that their .meas lines have a stretch to read from. All say AT= as in LTspice's help.
Every coil has a millionth of an ohm, because LTspice's own check refuses rings of voltage sources and coils without any ohms. None of the older
sheets had such a ring with the materials they name.
Sheets M7 and M7b: Kelvin's net of 1889.
