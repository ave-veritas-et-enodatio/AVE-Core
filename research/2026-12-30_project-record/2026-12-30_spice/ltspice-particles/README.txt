LTSPICE CIRCUITS FOR LIGHT, THE ELECTRON, THE PROTON AND NEUTRINOS          30 December 2026, version 6
Guide with pictures, results and limits: https://claude.ai/artifact/BwaokKwNMejLimCkPaYKdL

START
1. Unzip everything into one folder and keep it together. The drawings use symbols of their own from this folder.
2. Open 0b-one-stretch-drawn-open.asc and run it. Then sheets 0 to 16d. Each sheet says what to click and what to expect.
3. To test another particle, change one line in the sheet: .include particle-electron.txt
   (particle-light.txt, particle-electron.txt, particle-proton.txt, particle-neutrino.txt)
   Sheets 10, 11, 12, 14 and 16 to 16d are for one kind of particle each and need no swap.

WHAT WAS AND WASN'T RUN
Every sheet was read back from its drawing and run in ngspice 42. Nothing here was run in LTspice yet.
ngspice skips the .meas and .step lines. check/meas.py works out every .meas line from ngspice's waves by the rules in LTspice's help, and they
agree with results.tsv. The .step lines were not run as they stand: the scripts set the same values one by one.
ngspice also ran without the millionth of an ohm that every coil has for LTspice, and sheets 16b and 16d with a faster solver of its own
(.options klu, which LTspice doesn't know).
If a drawing gives trouble, open the .cir file of the same name in LTspice: it is the same circuit as text.

UNITS
Volts, amperes and ohms are the real ones.
Seconds, henries, farads and joules are the real ones times SLOW. Hertz are the real ones divided by SLOW.
SLOW is 1e20 for light and the electron, 1e23 for the proton, 1e13 for the neutrino. So every digit is the real digit.
Sheets 16 to 16d (color) have units of their own: 1 V = 1 MeV for one unit of color's flux, 1 C = one unit of flux, 1 J = 1 MeV. A voxel is 0.2 fm there.

FILES
0-...asc to 16d-...asc   the sheets               .cir    the same circuits as text
vac_*.asy                the symbols              vacuum.lib    the parts (lines, windings, loads, meters)
                                                  color.lib     the voxel that asks a price for color's flux, and the slip part
particle-*.txt           one file of settings for each particle
results.tsv              all marks and readings, with the measured values
check                    the scripts behind results.tsv. They need Python 3 with numpy, and ngspice:
                         python3 check/chk.py          reads every drawing back
                         python3 check/final.py rest   and   python3 check/final.py push   run the benches
                         python3 check/table.py        writes results.tsv
                         python3 check/echo.py         runs sheet 13 and adds its rows
                         python3 check/bench3.py       runs sheets 14 to 16d and adds their rows (marks: marks3.py, marks_slip.py)
                         python3 check/loops.py        looks for rings that LTspice would refuse
                         python3 check/meas.py         works out the .meas lines by LTspice's rules
                         python3 check/half_turn.py    why "alike in all directions" alone doesn't bring the half turn
                         python3 check/gyrator_needed.py   why three directions with a voltage need gyrators
                         python3 check/star.py         what color costs on even and uneven nets, without a circuit (needs clarabel, from pip)
                         python3 check/smooth2.py      the plain price in smooth space, from below and from above (the same)
                         python3 check/marks_net.py    the numbers behind the marks of sheets 16 and 16b
                         python3 check/calib.py        the two values of sheets 16c and 16d, from the pull and the depth of a long string
                         python3 check/tilt_deep.py    the same string along slants, and in three directions, without a circuit
                         python3 check/near_arms.py    how thin the star is: the price of 16b against the slip parts of 16d, counted the same way
                         python3 check/middle.py       what the star's middle saves, and one color alone fed against the middle
                         python3 check/three_deep.py   in three directions the string's pull hangs on the voxel's size
check/make               the scripts that wrote the sheets, symbols and library

WHAT IT IS
A consistency check: Dirac's equation for one direction, written in coils, capacitors and windings, with Planck's constant put in.
Nothing here is a prediction.

NEW IN VERSION 6
Only words, and two small scripts. Every circuit is that of version 5. A second reading by another Claude corrected sheets 16b, 16c and 16d:
- Color's string is a strain. While it is held nothing runs in the circuit. What squeezes it are the volts on the slip parts, which keep 414 of the
  1,169 MeV. One can read those volts as magnetic charge that runs round the string, if there is such charge. The circuit doesn't show it.
- On sheet 16d one color alone does get in, because each end is fed against the middle. On 16b it doesn't, because the neutral is missing.
- What nobody told the star is how much its middle saves: 109 MeV. Lattices have 131 +- 7. That a long arm pulls like the string had to come out,
  because the three slip parts at a corner are alike.
- In three directions the pull stays the same however long the string, but it gets stronger the smaller the voxels are, without an end so far.
- The slip part exists as one thin cold wire. A net of them nobody has built.

NEW IN VERSION 5
Sheet 16c: a string that holds itself together, without a price. A new part, the slip part, sits at every corner where four voxels meet. Its volts
go as the sine of the flux that has gone round the corner, so a whole unit costs nothing and half a unit costs the most. The string keeps its
width by itself, and every further step costs the same.
Sheet 16d: the same parts with three ends. The star comes out by itself, with thin arms, and no rule for colors that cross is needed.
Put in by hand: that flux counts in whole units, three phases, three equal slip parts at a corner, and two values set on a string between TWO ends
(its pull, and how deep its field reaches into the vacuum). Known physics: Polyakov's string of 1977, a superconductor for magnetic charge.
Words corrected after another Claude checked the sheets: on 16b a star and a delta cost the same; one color alone gets nothing in there simply
because the neutral is missing; three directions with a voltage take gyrators, or every line twice (sheet 15).
All sheets over time now say .options plotwinsize=0. Without it LTspice thins the waves out before it measures them.

NEW IN VERSION 4
Sheet 16: color between two ends. A new part, a voxel that asks a price for the flux it carries, gives a pull that doesn't fall with distance.
Sheet 16b: color between three ends, as three phases without a neutral. One color alone gets nothing in.
Put in by hand: the price (0.9 GeV for each femtometer), three phases, no neutral, and that crossing colors pay in full.
That price gives what three ends cost, not how thin the strings are: the longer the arms, the less of the joules sits near them (82 % within one
voxel of an arm at 4 steps, 58 % at 8). Sheet 16d mends that: 92 and 91 %.
Sheet 3 runs three beats round the one that counts, so that its .meas line has a stretch to read from. All .meas lines say AT= as in LTspice's help.

NEW IN VERSION 3
Every coil has a millionth of an ohm. LTspice's own check refuses rings of voltage sources and coils without any ohms, and sheets 0, 0b, 6, 10
and 12 had such rings. In version 1 and 2 they may stop with a message about an over-defined circuit matrix. Please use this one.
Sheet 14: light on two lines with one coil between them, and the W and the Z from the same coil.
Sheet 15: weight on one wire, and the charge as a second wire with gyrators between.

NEW IN VERSION 2
Sheet 13: the electron next to two other drawings, a plain coil to ground and a bare voltage. The log of sheets 1, 3 and 13 shows plain numbers, not decibels.
