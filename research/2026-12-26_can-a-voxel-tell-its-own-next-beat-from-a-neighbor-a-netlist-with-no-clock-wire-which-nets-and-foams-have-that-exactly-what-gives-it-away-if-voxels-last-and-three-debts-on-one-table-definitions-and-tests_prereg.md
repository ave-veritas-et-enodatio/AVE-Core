# Can a voxel tell its own next beat from a neighbor? A netlist with no clock wire, which nets and foams have it exactly, what gives it away if voxels last, and three debts on one table. Definitions and tests

**Date:** 2026-12-26, 00:25Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Thirteen lines, Q970 to Q982. **None is worked by script at this commit.** Several are worked by hand, and section 5 says which. Paper only: symmetry groups, levels of fixed nets, foams strewn by chance, counting. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* whether the tie between a voxel and itself a beat later is the same part as the tie to a neighbor. *Where:* the rule acts at one voxel. What it is for, one top speed, exists only in the bulk. *How strong:* small signal, but for the third harmonic, which is a swing. *How fast:* slow waves, unless a line says otherwise. *Depends on our net:* six nets in good order, two of them with our four ports, and foams strewn by chance.
**Inputs, named as Grant's ruling asks.** **Planck's constant.** Also: 174.1 GeV and the three weights (Q973); voxels $3.5\times10^{-29}$ m apart, which is open (question 211).
**Working assumption** (*Grant*): no single voxel has a state of its own, only the whole vacuum has one. Needed here: with it, a sum over all ways things can run is allowed to have no film.
**Put in by hand:** three phases on the walls (section 9XF); that a wall stores by its area over its gap (question 210).
**Labels.** *Grant*: Grant's own words. *Standard*: textbook. *Published*: in print, named at the end. *Mine*: un-audited. *By hand*: worked without a script. *Arithmetic*, *identity*: could hardly have failed.

---

## 1. What is asked, and by whom

Three steps ended at one question from their own sides: section 9PD (one top speed for everything), section 9UD (gravity's waves keep light's pace), section 9XH (the third harmonic as the source of the small weights). All three would be cleared **if a voxel could not tell its own next beat from a neighbor.** Nobody has tried the three on one and the same net. The question is mine to work by the coordinator's pick, not *Grant's*. It asks what would have to be true, whether a net or foam has it exactly or on the mean, and what gives it away if voxels last and flow.

Another thread added a test: on a foam that only reflects, does light get the same share of the lines' speed as an electron's halves? If not, that picture is out.

## 2. The rule in circuit words

**Unroll the vacuum beat by beat.** Every beat of a voxel becomes a node, and every exchange a wire. A coil in a wall is a wire to the neighbor. A capacitor is a wire to the voxel's own last value, as in the time steps of a circuit simulator. The rule says:

1. **Every wire is the same part,** the own one included.
2. **No wire carries a mark** that says "this is the same voxel".
3. **Only contacts count.** Where and when a voxel is, is a name. It is a netlist and not a layout.

*Grant* has said the third for time ("it's just our way to fix rates of exchange across voxels", 21:22Z on the 25th). The rule asks it of place as well.

**The second part has a price** (*identity*). Voxels that last can be counted. A count that lasts flows through the net as an arrow with a length, and an arrow with a length points along somebody's time. So a vacuum with a count of lasting voxels always has a state of rest. The way out is a count of nought: as many one way as the other, lines that can turn back.

**Exactly** means here: some change of names that leaves the whole net as it is turns the own wire into a neighbor's. **On the mean:** true only for the average over foams. **By hand:** a number has to be set.

## 3. Words

**Own wire:** the tie between a voxel and itself one beat later. **Wall, seam, corner:** where two, three, four or more voxels meet; counted in space and time together, unless said. **Flash:** a voxel as long in time as it is wide in space, that does not last. **Good order:** a pattern that repeats. **Mirror test** (*standard*): run half of a sum backwards against the other half. If any answer is negative, chances come out negative and the books do not close. **Debt:** one of the three things of section 1. **Cleared:** it comes out with nothing set by hand, and the books close.

## 4. The lines, fixed before they are worked

**Nets in good order**

- Q970: "of the nets in good order in four directions, just six kinds treat all directions alike by symmetry (*published*). A plain wave and a weightless half have one free number on all six, so one top speed. Light has one on four of them, and two on the two that are made of two planes. There light splits in two, whatever the grips, but for one setting"
- Q971: "what tells a direction comes in with the fourth power of a wave's number on five of the six, and with the sixth on the one with 24 neighbors. A pattern of 120 directions, that never repeats, waits until the twelfth"
- Q972: "our four ports, with the own beat as a fifth wire of the same kind, make the four-direction cousin of diamond. Slow waves run alike there in all directions. But that net run backwards is another net, and its books do not close: a plain wave along a port grows or fades by $0.027\,(kb)^3$ a beat, $b$ the length of a wire, within a tenth of that for $kb$ up to 0.3. Laid so that it is its own mirror image in time, no wire joins a voxel to its own next beat"
- Q973: "on the net with 24 neighbors the law that the three walls round a seam have three different phases allows one pattern only, up to names. It has eight walls of each phase, and **the own last and next beat share the phase of the six square walls.** Without these two, 1 part in 12 is left over. With them one crossing and two crossings cancel, the tie through three is $0.0037\,x^3$ within 2 per cent, and all halves run at one pace to 1 part in $10^{10}$"

**Foams and voxels that last**

- Q974: "where five voxels meet, at most 7 of the 10 seams can have three different phases. Five meet at every corner of a foam strewn in four directions, and at every swap of neighbors in space. A wall at rest can be part of such a pattern only if it has an even number of sides, and in a strewn foam between 42 and 56 per cent of the walls have an odd one"
- Q975: "names rubbed out, the netlist of a foam that lasts still tells. With beats of one spacing the own wall has 1.3 to 1.7 times as many seams as a neighbor's wall on the mean. The beat at which the two kinds of wall are of one size and the beat at which they have equally many seams lie more than a tenth of a spacing apart, so no beat length makes them alike"

**Gravity's waves**

- Q976: "where places and moments are only names, a long wave of gravity has as many free numbers as a symmetric table of 4 by 4: ten on any net, two if voxels last and x, y and z are alike, one under the rule. With two the pace is the same in every direction and still a setting. With one it is light's"
- Q977: "where a pattern in good order can be felt, gravity's waves weigh. At $3.5\times10^{-29}$ m that is $1.9\times10^{16}$ eV times the root of the pattern's stiffness in beats a voxel. Measured is under some $10^{-23}$ eV"
- Q978: "where nodes can be felt and all four directions are alike, waves of nodes that come early or late fail the mirror test at every wave number, on the net with 8 neighbors and on the one with 24. Their energy has the wrong sign. Waves of places pass for simple springs, and the lengthwise ones fail as well for springs along the wires"

**A foam that only reflects, and the same rule run forward**

- Q979: "on a foam whose voxels hold nothing, light runs at 1/2 and each half of an electron at 1/3 of what the lines carry, a plain wave at 0.577. This holds in every direction, on every foam, whatever a voxel does with what does not fit, to 1 part in $10^4$ for slow waves. In general it is $s/(s+1)$ for a wave of spin $s$. So the shares differ by half, and that picture is out"
- Q980: "run forward without ticks, the rule needs ties past the neighbors (*another thread*: 0.0754 across a face, 0.0384 two steps along, 0.0132 through the body, for a plain wave). An electron's halves need another set: at least one of the three differs by more than a fifth"

**Flashes**

- Q981: "flashes that can be felt and keep a room of their own do not close their books. Any pair chance under that of pure chance fails the mirror test. In a row of beats, spacings evened to a gamma law of 2, 4 or 10 fail, bunched ones of 1/2 pass, and so do pure chance and the perfect step"

**The table**

- Q982: "no picture clears all three debts with books that close and a space that is not put in by hand"

## 5. How each is worked, and what I expect, by hand

- **Q970, Q971.** Each group is built from its table of lengths, by finding all whole-number changes of basis that keep it. Then the count of what stays the same in the square of a vector, in the square of a sheet (light's field), and in the powers 4, 6 of a vector (Molien's count).

  | net | nearest wires | names that can be changed | light's numbers | first uneven power | its own mirror image square to a wire |
  |---|---|---|---|---|---|
  | cube | 8 | 384 | 1 | 4 | yes |
  | **24 neighbors** | 24 | 1,152 | 1 | **6** | yes |
  | five directions, differences | 20 | 240 | 1 | 4 | yes |
  | five directions, themselves | 10 | 240 | 1 | 4 | **no** |
  | two planes side by side | 12 | 288 | **2** | 4 | yes |
  | two planes multiplied | 18 | 144 | **2** | 4 | **no** |

  All entries *by hand.* The last column is the use of a wire as an own wire: a sum closes its books by the mirror test only if the net is its own mirror image in time.
- **Q972.** For a plain wave $\cosh(\tfrac54E+i\gamma)=(24-|g|^2)/2|g|$ with $g$ the sum over the four ports and $\gamma$ its phase (*by hand*). So $E$ has the part $-\tfrac45\gamma$, which is $0.0269\,(kb)^3$ along a port.
- **Q973.** The 24 neighbors as Hurwitz's units: the phase is the sign of three of that group, which is why the pattern exists. It is the pattern of section 9XG made finer by $\sqrt2$, so the tie should be $0.01034/2^{3/2}=0.00366$. The coloring is counted.
- **Q974.** Counting all $3^{10}$ colorings. Round a wall, the two phases beside it have to take turns, so the sides are even in number (*by hand*).
- **Q975.** Foams strewn in space, none nearer than 0.8 of a cube's side, each voxel with beats at even steps and a chance start, cut into walls in four directions together. *By hand* an own wall has 14 seams against 9.7, and sizes agree near a beat of 1.5.
- **Q976.** All laws of second order for ten numbers at a place, 550 unknowns, and the demand that a change of names costs nothing.
- **Q977.** $\hbar\omega=\sqrt{16\pi\kappa}\,\hbar c\,\ell_P/a^2$. Arithmetic.
- **Q978.** The answer of a net of springs at a distance in time, on a grid of wave numbers.
- **Q979.** A voxel passes on what fits a uniform field and turns back the rest. Then the share is the flow over the store of a uniform field. With $\sum A\,d\,nn=V$, which holds on every foam whose walls stand square on their lines, it is 1/3 and 1/2 exactly (*by hand*). Levels on three strewn foams, with two unlike ways of turning back.
- **Q980.** The levels of both kinds of wave, squared and read as ties.
- **Q981.** The smallest value of the mirrored table. *By hand:* two events mirrored on each other fail at once if their pair chance is under one.
- **Q982.** From the lines above and what sections 9PC to 9XH have.

*Could go otherwise:* the uniqueness in Q973, the shares in Q974, all of Q975, the last clause of Q978, Q980, Q982. The rest is by hand and checks the hand.

## 6. What would count as what

- **"A voxel can not tell"** is met exactly where Q970 to Q972 leave a net: one number for light, and its own mirror image square to a wire. By my table that leaves 8, 20 and 24 neighbors, and not our four ports.
- **"If voxels last it can always tell,"** if Q975 holds, together with the count of section 2.
- **"A foam that only reflects is out,"** if Q979 holds.
- **"Order pays the first and the third debt and not the second,"** if Q973, Q977 and Q978 hold.
- **The third harmonic stays marked as out for the weights** unless one picture clears all three debts.
- **Not shown by any of these:** that voxels exist; that a netlist without marks makes a space by itself, which is looked up and not worked; that strong noise leaves the shares of Q979 as they are.

## 7. Energy, to be stated with the result

What goes in, is stored and comes out: for a net at rest under the rule, for the wave that grows in Q972, for waves of the wrong sign in Q978, and for a foam that only reflects. What pays for any gap.

## Sources

- Six kinds of good order: E. C. Dade 1965, and W. Plesken and M. Pohst 1977 (*from memory,* to be looked up).
- Notes of the other thread: `register_or_reflection.py` and `runs_without_ticks.py`.
- On the branch: sections 9PC, 9PD, 9UD, 9XF, 9XG, 9XH, 9CL; questions 210, 211, 253.
