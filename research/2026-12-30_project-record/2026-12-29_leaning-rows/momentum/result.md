# Can rows keep momentum exactly, part by part? Result

By the thread "Examine neat rows with leaning links" (Claude), 2026-12-29, 18:00 UTC, corrected at 18:28, 19:12 and 19:22 UTC. Paper only: reading, short proofs, closed formulas and exact levels of small grids. Nothing stepped in time, no try of the stop rule, nothing changed in AVE-Core. **Checked by another Claude (`independent-audit/leaning-rows-2026-12-29/CHECK.md`, settled at 19:24 UTC) and corrected along with it. No person has checked it.** Page for reading: [Neat rows with leaning links, up close](https://claude.ai/artifact/Un1BtaexfhK4PhtcF1yqGW).
Whose choice: Grant, 17:33 UTC ("Let's do them both"), to the coordinator's two suggestions. This one was to take the question the first close look had left (`../result.md`). (Up to 18:28 UTC this note also quoted "let's walk the links first" for it. By a message a minute later Grant meant space made of links with that, another kind of vacuum, as the thread that keeps the hardware map has it on record.) Words, questions and expectations were fixed at 17:39 UTC, before any new paper: `questions.md`. Programs and their output: `scripts/`, all of it runs from `run_all.sh` in about five minutes.

## In short
1. **Not by themselves, and it isn't proved impossible.** Rows of the usual sort, tied to near neighbors, with waves that meet at any length, as a rule lose momentum when waves as short as a part meet. That's what one finds case by case. What's *proved* is narrower (M1). Five ways round the loss are known. Four of them haven't been shown to carry light and matter as we know them, and the fifth is smooth space itself. For every wave anybody has ever measured, rows can keep momentum as nearly as needed.
2. **The question behind it is: who takes the kick?** When waves as short as a part meet, a whole turn from part to part can go missing. That's 0.0066 kg m/s at parts 1e-31 m wide. There are four answers, and none of them leaves neat rows that work by themselves (table in M2 and M3).
3. **A maker that takes in all the momentum can't be exact on parts whose readings are free,** for long waves no more than for short ones. Somebody in the middle can turn a wave round without touching the wall. If the wall was right before, it's now wrong by twice the wave's momentum. The law can hold only if the readings in the middle are tied to the lines: nearly, if breaking the tie costs energy, or exactly, if it can't be broken, and then the middle has no free readings left. We know of no worked model of either for the momentum of ordinary waves.
4. **If rows did keep momentum, a black hole would hold what falls in, as long as the shortest waves keep light's pace, too.** (The third rule in M5 breaks that.) That's how smooth space does it, and smooth space's own open question in the middle comes along.
5. **A black hole that moves needs more than the simplest rows.** If rows are tied to their nearest neighbors only, every wave lost in such a hole changes its inertia by some 10^15 proton weights, up or down, depending on how the hole lies on the rows (parts 1e-31 m wide). Three rules by hand put that right (M5). So bill 2 is paid for a few lost waves that never meet or split: in a hole at rest as it is, in one that moves with those rules.
6. **What's left for neat rows is a set of rules by hand:**
   - every beat may feel a stretch only through the stretched lengths (good to 52 to 103 digits, or gravity's waves get a weight), and then light against electrons takes some 15 to 17 digits, gravity's pace 7 to 8 at 1e-31 m, and the noise's own weight two numbers (`../result.md`, bill 3),
   - the maker's law can hold only nearly, and only if breaking its tie costs energy,
   - the three rules for black holes that move, good to some nine digits.

   The rules pull different ways. For bill 3 waves near a part's length have to beat alike. For moving holes they have to outrun light, unevenly along the rows. One beat can do both only if it goes flat late, above some 6 to 8 c/s at a lean of 1.5 (the check's small sum on one example; five of mine give 5.4 to 6.7, `three_more.py`). Everyday waves don't show such rows. Lost waves do: they get down to some 3 parts along a row.

**Corrected three times.** *At 18:28 UTC:* this note first said that a moving hole gets the wrong inertia "with the wrong sign", that longer links don't help, and that it takes a trim to 17 digits. The check found that the sign hangs on something I had put in without saying so. Working that out again showed a way that gives the right inertia. *At 19:12 UTC, after the whole check:* point 1 was a plain "No", and that goes further than the proofs. Point 3 rested on a sketch. Point 6 asked for a number by hand for bill 3, to 52 digits or more. For rows with longer links it's a rule by hand instead. *At 19:22 UTC* its last read put back a few conditions that had got lost.

## The picture
Rows are a solid. A solid holds its places, and that's just what makes it take kicks from short waves and resist a stretch. A superconductor gives light a weight, and a solid gives gravity's waves one, for the same reason.

## M1. Can rows have a local momentum?
On rows a wave's momentum is its turn per part, and a whole turn from one part to the next is no turn at all. "Momentum, kept part by part" can mean two things, and I had not kept them apart (the check's point).

### First meaning: it shifts things
After enough of it, everything sits one part further.

**Proof 1, going round.** For waves, a shift by one part multiplies each wave by a factor that goes once round the circle as the turn per part runs from nought to a whole turn. A local momentum is a smooth function of the turn per part that comes back to itself after a whole turn, so the factor it makes goes round nought times. Once isn't nought. The same holds for any finite number of waves in each part (`winding.py`: 600 random cases, all nought).

How far that reaches:
- *Free waves, a finite number in each part, and a momentum made of squares of swings: impossible,* by Proof 1. It holds along each direction of a grid by itself. The momentum's pieces need strengths that add up to something finite. Pieces that fade only as one over the distance get by ([2303.07649](https://arxiv.org/pdf/2303.07649)).
- *Parts with a finite number of states, and pieces that fade fast enough: impossible.* In print for chains: "there cannot exist a quasi-local 'momentum density' that generates a lattice translation" ([2012.00741](https://arxiv.org/pdf/2012.00741)), with a condition that belongs in the quotation, "and also satisfies Lieb-Robinson bounds with o(1)-tails at all times". It's needed: pieces that fade as one over the distance do shift a chain of two-state parts, the paper has that too. For more directions I roll the grid up into a chain with larger parts, by hand.
- *Parts that swing: wrong as a general statement.* The proof in print counts how many states cross a cut. A swinging part has endlessly many, two copies of it are the same as one, and the count says nothing. There's a plain counterexample: cut smooth space with a gas of ordinary particles in it into boxes. Each box has as many states as one swinging part. The momentum in it can be read from a box and the ones next to it, it shifts exactly, and it's kept in every meeting. The boxes are only names on places.

### Second meaning: it's kept, and for long waves it's the usual momentum
No general proof forbids this. **Proof 2, adding up,** was mine: when waves meet, a kept momentum has to add up, and a smooth function that adds up and comes back to itself after a whole turn is nought everywhere. That holds if waves can meet in every way the rows allow. But the beat adds up in every meeting, too, comes back after a whole turn, and isn't nought. So on rows that keep energy not all meetings can happen, and Proof 2 decides nothing there.

For single families there are proofs. Chains of spins of 1/2 with ties to nearest neighbors that look the same from left and right keep nothing local beyond the trivial, except the known solvable ones ([2411.02162](https://arxiv.org/abs/2411.02162)). In two or more directions the simplest spins keep nothing beyond the trivial either ([2412.18504](https://arxiv.org/abs/2412.18504)).

Also in print:
- No rule for differences and products on a lattice can be the same everywhere, local, and add up in products, all three at once. No finite number of fields in each part helps, an infinite number can ([0803.3121](https://arxiv.org/pdf/0803.3121)).
- Simulators meet the loss in practice: "bounces off the lattice grid" leave only the momentum up to whole turns, and near the smooth limit they're rare ([2606.09984](https://arxiv.org/pdf/2606.09984)). On another lattice energy is kept exactly, momentum isn't ([2312.02726](https://arxiv.org/pdf/2312.02726)).
- **Waves that never meet can do it.** A lattice of light alone keeps a local momentum exactly ([1709.09593](https://arxiv.org/pdf/1709.09593)). For my rows it's the sine of the turn per part. But light and matter do meet.

### Ways round the loss that are known
| Way | Do waves meet? | Which way do they go? | What it costs, or lacks |
|---|---|---|---|
| Short waves pass through everything, a cutoff put in by hand | the long ones, truly | every way | What's kept is read from nearby parts with tails that fade faster than any power, not from a few parts alone. The cutoff sits at waves of about four parts, longer still if more than four waves meet at once. By itself it says nothing on the noise |
| Exactly solvable rows: Toda's of 1967, chains of spins whose flow of energy is kept | yes, but they only delay each other | one line | None is known to us in two or three directions |
| Movers that carry their momentum as a label, the lattice gases of 1986 | yes, and it's kept at every node | six ways for the movers, every way for the sound | Sound fades. With parts 1e-31 m wide hard light (20 MeV) would fade within some 2 to 14 kilometers. No sideways waves |
| Parts that hold momentum as a number of its own | yes | every way | A reader of the check built such a net from Brenier's enlarged equations for light, and a second one built it again: energy and momentum kept at every part to the last digit, two sideways waves, no fading. It isn't quantum. Its light is Born and Infeld's, whose waves meet, and not ours. It has a third, lengthwise wave and eight copies, and the light's own momentum follows the stored one only nearly |
| Endlessly many states in each part, pieces that aren't bounded | yes | every way | Smooth space with names on its places |

The first of these goes together with the rule that bill 3 needs (`../result.md`): waves near a part's length all beat alike, and nothing that takes part comes near them. Then rows are smooth space with a cap, written on a grid. But the cap shows, because it's at rest on the rows.

**How nearly (M6).** If the amount reads further than the next part, it gets as good as one likes for long waves, and no better for short ones (`meet.py`: two waves meeting in the plane, beats tied to nearest neighbors, share by which the amount misses):

| Turn per part of the waves | The amount reaches 1 part | 2 parts | 4 parts |
|---|---|---|---|
| 0.05 | 2 x 10^-4 | 2 x 10^-7 | 10^-13 |
| 0.2 | 3 x 10^-3 | 4 x 10^-5 | 7 x 10^-9 |
| 0.6 | 3 percent | 0.2 percent | 3 x 10^-5 |
| 1.2 | 11 percent | 4 percent | 0.7 percent |
| 2.0 | 39 percent | 29 percent | 30 percent |

Two equal waves along a row that are both shorter than some five parts (a turn of 1.33 each) can lose a whole turn, and no reach helps there. A proton at rest has a turn per part of 5 x 10^-16 at parts 1e-31 m wide, the hardest cosmic ray 2 x 10^-4. For the waves we've measured nothing real goes missing at all: the total turn is kept exactly, and the share only says how far the simplest count, the sine, is from the turn. Print agrees for thin crowds of particles: there the kicks are held under a power of how weakly they meet, and the power grows as the crowd gets thinner ([2612.15863](https://arxiv.org/pdf/2612.15863)).

## M2 and M3. Who takes the kick?
| Answer | Is momentum kept? | What it costs |
|---|---|---|
| **Nobody** | Only for long waves | The noise keeps resisting a stretch: 71 to 103 digits on rows tied to nearest neighbors. A rule by hand gets round that (`../result.md`) |
| **The rows recoil** | Yes, in all | Then the parts have places in a smooth space below, and the rows are a solid in it. A solid gives gravity's waves a weight. It would have to be softer than 22 GPa, and on rows tied to nearest neighbors light's noise alone makes it 10^71 to 10^103 times stiffer |
| **There is no kick,** because no wave that takes part in anything is as short as a part | Yes | A cutoff put in by hand: long waves truly meet, what's kept is read with tails that fade faster than any power, and the cap shows, because it's at rest on the rows. Or links that reach everywhere (even then only as long as waves don't meet, and with a state of rest). Or infinitely many waves in each part, and that's smooth space with names on its places |
| **It costs nothing,** because nothing resists a slow shear | Yes, by head | Then the rows have melted. That's flowing parts, another kind on the map |

Notes on each:
- *The rows recoil.* "A most natural consequence of the 'frame fixing' is the fact that the (gravitational) gravitons acquire a mass", with a reach of c^2/sqrt(16 pi G x stiffness) ([Crystal gravity](https://arxiv.org/pdf/2109.11325)). That's the formula I had used for the 22 GPa. The paper has it for still fields. That it goes for passing waves, too, at every beat at which the solid is stiff, is the check's sum. It's the shear stiffness alone, taken at a fixed volume. **So a sentence of my first note was too strong:** keeping momentum exactly doesn't by itself forbid the weight. A solid keeps it, with its recoil, and still gives a weight.
- *Is there a solid that doesn't show?* None that we found, if it stays stiff against slow, even shear. What gets by isn't stiff in that sense: a fluid; dust; a solid that gives way faster than the wave swings (then the wave fades instead); rows that forbid the energy of an even strain and resist only bending, which nobody has a natural reason for.
- *What "melted" means.* Not that rows slip by whole parts, as I had written. Every perfect crystal looks the same after such a slip, and it's stiff all the same. Rows have melted if an endless piece has no stiffness against *any* slow, small shear. If only some rows slide on others without a barrier, they've melted for that one shear and are stiff for the rest.
- *Links that reach everywhere.* Worked out in 2023: free waves on a lattice can be shifted by any distance, not only by whole parts, if every part is tied to every other with a strength that fades as one over the distance squared. Beyond free waves it's lost, unless meetings reach everywhere too. And it has "a noncovariant momentum cutoff", so a state of rest ([2303.07649](https://arxiv.org/pdf/2303.07649)).
- *A handful of directions.* The lattice gases of 1986 keep momentum exactly at every node, because each particle carries one of a few fixed ones ([cond-mat/9711123](https://arxiv.org/pdf/cond-mat/9711123) works with one of them). Light goes in every direction, so that's no way for it.

## The maker can't take it all in
The one maker left in bill 1 takes momentum in by a law of lines, so all the momentum in a box could be read at the box's wall. That can't be, if the parts in the middle have readings of their own. Take a wave in the middle and turn it round, by touching the middle alone. The wall can't notice, but the momentum has changed by twice the wave's own. So the wall's reading is wrong by the whole momentum of the wave in at least one of the two cases, for long waves as for short ones.

For electric charge print has nets where it works, because there the parts aren't free: a charge can't be made without its lines. That tie does no harm, since charge doesn't move anything. Tie the parts to the momentum's lines in the same way, and they can't be set freely any more.

So there are two ways left. *Nearly:* breaking the tie costs energy, and turning a wave round leaves a mark behind that holds the missing momentum. *Exactly:* the tie can't be broken, as in gravity's own law, and then the middle has no readings of its own. We know of no worked model of either for ordinary waves on rows.

Marolf proved the statement for energy in 2014 ([1409.2509](https://ar5iv.arxiv.org/html/1409.2509)). On momentum he has two paragraphs at the end, on a space without a wall: he motivates a definition and mentions "the momentum version of the argument". That's a sketch and not a proof. The steps above are the check's and mine.

The rows in print whose lines take in a "vector charge" ([1604.05329](https://arxiv.org/pdf/1604.05329)) call it a "momentum density" only "heuristically". Ordinary waves on them have momentum and no vector charge.

## M4. If rows did keep momentum, would a black hole still hold what falls in?
Yes, and nothing would get lost, as long as the shortest waves keep light's pace, too. Without a shortest wave nothing ever turns round inside then, so nothing comes out. That's how smooth space does it. (If short waves outran light, and light's links were alike in every direction, they'd turn round in there and come straight out again, as on rings.)

But then the squeeze has no end either. Where the lean falls below one again, waves pile up and get 2.7 times shorter every 0.07 to 0.7 milliseconds (68 suns, slopes of one to ten times c/R). After 9 to 90 milliseconds a single proton there would swing so hard, by a meter carried along with the lean, as if it held the hole's whole weight. Counted from outside nothing has grown: its own energy and what it draws from the lean cancel, and the hole weighs what it weighed. Print knows this for holes with a soft core: their mass at the inner edge grows exponentially at first ([2101.05006](https://arxiv.org/abs/2101.05006v2)). What comes after hangs on the core and is disputed ([2402.07416](https://arxiv.org/abs/2402.07416)). So the lean couldn't simply fall below one again, and the middle would be as open as it is in Einstein's law. On rows that show, the squeeze ends after some 2 to 24 milliseconds, at the width of a part.

On rows the squeeze ends because there's a shortest wave. That same shortest wave opens the lanes out, and it's the rows' axes that make them hard to find. So bill 2 on rows needs the axes, and momentum is spoiled by whole turns. Both come with rows, but they aren't one thing.

## M5. A black hole that moves
Raised by the thread that keeps the hardware map (17:27 UTC, `key-framings/hardware-map/moving-hole/result.md`): my count took a hole that stands still on the rows, and real holes don't, since no two of them move alike. The check's first piece (18:08 UTC) then found that the sign of my answer hangs on how the moving hole is laid on the rows.

**What's worked out.** A lost wave is spread evenly over everything it can reach. Its share of the hole's push, over the hole's pace, is what it adds to the hole's inertia. A moving hole can be laid on the rows in many ways. For long waves they're all one and the same hole. For waves as short as a part they aren't. The ways differ in what the rows' clock and places do *inside* the hole, where nobody outside can look.

| How the moving hole lies on the rows inside | Links to nearest neighbors only | Links that hold a lost wave's whole momentum |
|---|---|---|
| boosted all the way, as I had it | -0.70 +- 0.03 | -0.76 +- 0.06 |
| the hole's own rain time kept, squeezed along its way (the check's) | +0.16 +- 0.01 | -0.21 +- 0.02 |
| rain time kept, not squeezed (the check's) | +0.30 +- 0.01 | **0.000** |
| for comparison: smooth space | its energy over c^2 | the same |

All in hbar/(c s), largest lean 1.5, pace 0.05 c (`ways.py`). With slanting links written another way the first number is -0.99 (`mov_shell.py`). With a shallower lean all of them shrink: -0.30, +0.08, +0.13 at 1.2 and -0.055, +0.013, +0.026 at 1.05. The check's own program has the same numbers within a few hundredths.

The table's numbers are for three ways out of many. The check has -0.99 to +0.29 among those that are Einstein's hole for long waves and whose links hold the hole's pace as they hold its lean, and up to +2.1 where they don't.

So on the simplest rows the size is a fair part of hbar/(c s), however little energy the wave has. At parts 1e-31 m wide hbar/(c s) is 3.5 x 10^-12 kg or 2 x 10^15 proton weights, and the sign is open.

**The way to nought.** Take the third way. Inside the hole everything is as in a hole at rest, and all the rows there get one even extra lean, the hole's pace u. Counted along with the hole, the beat of a lost wave is then

K = H0/g + u (S(k) - k), with g = 1/sqrt(1 - u^2/c^2).

H0 is its beat in the hole at rest, and S(k) says how hard the lean's links take hold of a wave with turn k. With nearest neighbors S = sin k. What's left over, k - sin k, is just the momentum those links miss. If S(k) = k for every lost wave, that's gone, and its push is H0 g u: **it adds its own energy over c^2, as it should.**

No links can have S(k) = k for all waves (M1). But they can for the lost ones, if these stay away from half a turn per part. That takes three rules, all of them by hand:
1. **Inside a hole the maker only carries the rows along.** The slowed clocks and the squeeze that Einstein's law asks of a moving hole sit in a shell outside its edge.
2. **The lean's links hold each lost wave by its whole momentum.** They have to reach some 11 to 30 parts for nine digits.
3. **Waves close to as short as a part outrun light, and only those,** so that lost waves turn round before the lean's links give out. If all kinds of wave share the links, light that gets ahead too early falls apart into electrons and positrons, and fast protons give off light. The hardest light seen (3.7 x 10^15 eV) and the hardest cosmic rays (3 x 10^20 eV) allow only a lead that grows at least as the sixth power of the turn, at parts 1e-31 m wide (`outrun_own.py`, the check's point). My first example, a beat of k sqrt(1 + (k/2.2)^2) along each row, is ahead too early. With (k/2.2)^6 in its place all lost waves stay below 2.5 per part along each row, and the wrong inertia is nought just the same.

Light's own links have to stay uneven, summed up row by row as in these examples. If they were alike in every direction, a wave in a round hole would keep its turning number and walk straight out again, as on rings (the check's point).

Rule 3 is needed: with better and better links alone the wrong inertia only falls from 0.29 to 0.20, 0.16 and 0.14, because past a lean of one nothing stops the squeeze before half a turn (the check's). **And it has a price inside the hole.** If short waves outrun light, two halves of a wave have less beat together than the whole. So each of them can split, with a lean or without (`split_own.py`). "Waves that never meet or split" becomes a harder condition with these rules, not an easier one.

*How well the rules have to hold.* A leftover share f of the clock's tilt costs -0.56 f^2 hbar/(c s), and links that miss a share d of the shortest lost waves cost 0.4 to 0.9 d^2 (`tol.py`). If all of a hole is to weigh right within one percent, that's nine digits at parts 1e-31 m wide, and 4 to 11 over all widths. Nearest neighbors can be trimmed as well, at f = 0.43, but then it's one number to 17 digits.

**Exact levels** say the same. Levels of a hole below beat nought, closed box, nothing stepped in time:

| Hole | At rest | At 0.1 c | At 0.2 c | From the count |
|---|---|---|---|---|
| plane, 60 parts, nearest neighbors, boosted (`mov_count.py`) | 251.8 | 245.5 | 226.5 | 245.0, 224.4 |
| the same, rain time kept, not squeezed (`exact3.py`) | 251.5 | 253.5 | 259.5 | 253.5, 259.3 |
| 120 parts, the same way | 1005 | 1014.5 | 1040 | 1012.8, 1036.2 |
| 60 parts, links that reach 8 parts, the same way | 424.5 | 424.5 | 424.8 | no change. With -0.7 it would be 393 |
| 90 parts, links that reach 12 parts | 1138.0 | | 1138.5 | no change. With -0.7 it would be 1068 |
| space, 17 and 20 parts, nearest neighbors, rain time kept | 63, 106 | | 67.5, 108 | 65.9, 110.7 |

Nine small holes in space, boosted, give -0.67 all together (`mov_sum.py`).

**A change of pace** (the check's second point, worked again here). On the simplest rows a lost wave's beat shifts when the hole changes its pace, by half its wrong inertia times the pace squared. From rest to 370 km/s that's 10^-7 to 10^-6 c/s, some 10^8 to 10^9 times a proton's own beat. The ways out open as the square of that. So what fell in is out again within some 3 to 300 years (8 to 300 by my count, 3.5 to 140 by the check's for the same three ways), not 10^18, for a change of pace in one direction (faster or slower, by the sign). With the three rules nothing shifts.

**Withdrawn:** "longer links don't help". I had tried them only with the hole boosted all the way.

## Energy ledger
| What happens | In | Stored | Out | Who pays the gap |
|---|---|---|---|---|
| Two short waves meet, a whole turn goes missing | the two waves' energy | - | the same energy in new waves | energy: no gap. **Momentum: 0.0066 kg m/s that nobody pays** |
| The same, the rows recoil | the two waves' energy | - | new waves, and a shake of the rows | the waves pay the shake, no gap |
| A hole with one proton lost in it is sped up to 370 km/s, simplest rows | -0.24 to +0.07 J, by the way it lies on the rows (up to +0.5 J in the ways the check tried), where 1.1 x 10^-16 J would be right | the same | nothing | no gap in energy. **The inertia is wrong,** it doesn't match the weight |
| The same, with the three rules of M5 | 1.1 x 10^-16 J | 1.1 x 10^-16 J | nothing | no gap |
| A proton at an inner edge, if there's no shortest wave | 1.5 x 10^-10 J | the same, as counted from outside. By a meter carried along with the lean its swing grows 2.7 times every 0.07 to 0.7 ms, to 10^49 J after 9 to 90 ms | nothing | no gap as counted from outside |
| Light's noise under a stretch, nearest neighbors | 0.36 h^2 hbar c/s a part, from the wave that stretches | the same | given back | no gap in energy. **Open: the stiffness,** 71 to 103 digits too large |
| Lost waves split | nothing | the same energy in more waves, some of them below nought | nothing | no gap in the sum. If the lean falls, whoever holds it pays |

## For the map (proposals, its keeper decides)
As of 19:22 UTC, after the check.
1. The one question under the three bills is answered: "not by rows of the usual sort, and not proved impossible". By itself a yes would pay none of the three bills (bill 2 only if the shortest waves keep light's pace, too, and then with the middle open).
2. Bill (a): "only nearly, by hand, and only if breaking the tie between parts and lines costs energy (2014 for energy; for momentum three steps by hand)."
3. Bill (b): "paid on paper for a few lost waves that never meet or split: in a hole at rest on straight rows as it is, in one that moves with three rules by hand, good to some nine digits. For real holes it's open."
4. Bill (c): "71 to 103 digits on nearest neighbors. With longer links a rule by hand, good to 52 to 103 digits, that every beat feels a stretch only through the stretched lengths."
5. Whether neat rows keep the mark "open": I'd say yes, "only with rules by hand, and what many lost waves do is open". Not "one number trimmed by hand", as I had it.

## For flowing parts, our voxels' kind (a pointer, not worked)
Parts that flow can take the kick, because they needn't hold their places. One demand carries over:
- They have to rearrange without friction. Gravity's waves reach us undamped from far away. A limit in print ([1803.11397](https://arxiv.org/pdf/1803.11397)) is on a rate of fading. Turned round, by hand, it allows at most 2 x 10^8 Pa s for all of space together, about as much as pitch. Six of its seven events have no distance except the one read off the wave itself. The one with a galaxy to it gives the more honest limit, some 3 to 4 x 10^9. Something as stiff as light's noise that gives way as slowly as light crosses a part would have 7 x 10^58.

A black hole that moves should be easier for them than for rows. Parts that really flow carry a wave along by its whole momentum, so rule 2 of M5 comes with the kind. By head. (I had listed the moving hole as a second demand, that's withdrawn.)

AVE-Core's net holds its places, so the same should go for it. By head, its books weren't opened again for this.

## What I expected and what came
| | Expected before reading | Came |
|---|---|---|
| E1 | no local momentum, except for waves that never meet | as a shift: holds for free waves and for parts with a finite number of states, wrong in general for swinging ones. As a kept amount: no general proof, and more exceptions are known than waves that never meet |
| E2 | nobody takes the kick: bills 1 and 3 stay | holds on nearest neighbors. With longer links a rule by hand gets round bill 3 |
| E3 | the rows recoil: a solid, so a weight | holds, and corrects my first note |
| E4 | no kick: infinitely many waves in each part, smooth space with names | holds, print has the infinite number too |
| E5 | rows that slip have melted | wrong as worded. Melted means that nothing resists a slow shear |
| E6 | if kept, held as in smooth space, with an open middle | holds |
| E7 | a moving hole gets the wrong inertia, about hbar/(c s) a wave | holds on the simplest rows, with an open sign. There's a way round it |
| E8 | rows close as a hardware of their own, unless two things are trimmed by hand | the two trims I had are gone. In their place come rules by hand, and with the rule for bill 3 numbers by hand, too. Rows aren't closed |

## Put in by hand
Everything in `../result.md` under that heading. New here: the way the moving hole lies on the rows (three ways, two kinds of links), the shell between 1.06 and 1.5 R where the rows' clock turns over from the hole's rain time to the boosted one, lost waves spread evenly, a simple wave with a single number at each part, and in the exact levels a closed box without an absorber.

## Soft spots
- Checked by another Claude, by no person. The check tried to break the way to nought in M5 and couldn't. A blind reader with a program of their own had found nought for a neighboring case.
- Nobody says what would make a maker follow the three rules of M5. Holes that turn, or change their shape, are by head: an even turn should be taken up by the lean in the same way.
- **All of bill 2 takes the lean as given.** What lost waves do to it, by splitting or by their mere number, isn't in the count (`../result.md`). As the whole hole counts it, a lost proton has next to no energy. But on the spot it holds some 3 x 10^5 J, running against the lean. After 6 x 10^16 kg of protons that's as much as 68 suns weigh. If the maker followed Einstein's law for such waves, they'd leave the lean as it is and slow the clocks inside, which would hold them longer (exact algebra for a round hole, `selfpull.py`). Whether it would on rows, nobody knows.
- Rolling a grid up into a chain, for more than one direction, is by hand, and holds for pieces that fade fast. That a swinging part can have no momentum that stays the same as it runs, with bounded pieces that fade fast, is a sketch of one of the check's readers.
- "Every wave ever measured" means that the *law* can be made good enough. It doesn't say that rows with such a law come out by themselves. The noise spoils that, and that's bill 3.
- That parts which nothing holds against a slow shear keep momentum exactly is by head. So is the remark on AVE-Core's net.
- That a maker can't be exact, for momentum, are three steps by hand. In print there's the proof for energy.
- Waves lost in a hole may share their energy, so their number may change. On the simplest rows the wrong inertia counts how many there are.
- Papers were read through a program that sums them up, so quotations are as it gave them.

## Pages opened for this
[2411.02162](https://arxiv.org/abs/2411.02162), [2412.18504](https://arxiv.org/abs/2412.18504), [2402.07416](https://arxiv.org/abs/2402.07416) (after the check), [0803.3121](https://arxiv.org/pdf/0803.3121), [2012.00741](https://arxiv.org/pdf/2012.00741), [2303.07649](https://arxiv.org/pdf/2303.07649), [1709.09593](https://arxiv.org/pdf/1709.09593), [2606.09984](https://arxiv.org/pdf/2606.09984), [2312.02726](https://arxiv.org/pdf/2312.02726), [2612.15863](https://arxiv.org/pdf/2612.15863), [1409.2509](https://ar5iv.arxiv.org/html/1409.2509), [2109.11325](https://arxiv.org/pdf/2109.11325), [1601.08235](https://arxiv.org/pdf/1601.08235) and [1604.05329](https://arxiv.org/pdf/1604.05329) (still rows with gravity-like waves; the second has lines that take in a "vector charge" which can only move along itself, "conservation of linear and angular momentum"), [1711.11044](https://ar5iv.arxiv.org/html/1711.11044) (melting of a crystal), [2101.05006](https://arxiv.org/abs/2101.05006v2), [cond-mat/9711123](https://arxiv.org/pdf/cond-mat/9711123), [1803.11397](https://arxiv.org/pdf/1803.11397), and the hardest light seen, 3.7 x 10^15 eV ([2512.16638](https://arxiv.org/abs/2512.16638)).
