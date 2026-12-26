# A swap of the electron's two wires keeps its whirl, so it does not tie them. What turns the whirl takes a gyrator at every crossing, and the electron's two signs still have to be put in by hand. My first look was wrong

**Date:** 2026-12-26, 04:30Z by the clock (the evening of the 25th for *Grant*) · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited; one other thread has read the deciding steps (section 9). Paper only: a proof by hand, levels of tables of numbers on foams that stand still, and the lines at one corner counted whole. No engine, nothing stepped in time, no file on `main` edited, no claim minted. No black holes.

**Checked independently since, and corrected (remark of 2026-12-26, 07:36Z):** `research/2026-12-26_what-an-independent-check-corrects-in-the-two-steps-on-the-electrons-two-wires_note.md`. The answer stands, and firmer. *Void:* the joules of section 5's first table and of the third row of the ledger, as a difference of spin up and down. *Wrong:* "exactly alike" (opposite magnets), "two signs" (one, on foam), "nothing stored, no gap" (an end drags a trail), 17 of 25 (19).

**No lines were fixed for this step.** The proof came before any sum. What the scripts do is check it, or was *added after*.

**Tags.** *Where:* the whirl is a fact of one end. What ties the wires would sit in every wall, or in every wall and seam. Whether an electron is light is a fact of the bulk. *How fast:* at rest, and waves up to a step. *How strong:* small signal. *Depends on our net:* that a swap keeps the whirl does not. The numbers do.
**Inputs, named as *Grant*'s ruling asks.** **Planck's constant,** which makes lines and ends come in whole units. The price of an end, as a dial.
**Put in by hand:** that lines and partner lines exist; two alike wires (section 9CP); the strengths of the steps; in section 5 a gyrator in every crossing and two signs.
**Working assumptions.** *Grant*'s: an electron is the end of a field line; foam (a lean and not a ruling); no voxel has a state of its own; waves slow under strain (a ruling of 2026-12-21). "An end sits in a voxel" is short for a pattern of the whole vacuum.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook. *Mine*: un-audited. *By hand*: worked without a script. *Added after*: no line was fixed for it. One hop is $\hbar c/2d$, 452 J at $3.5\times10^{-29}$ m. A *step* is the strength of a wall step; where nothing else is said seam steps and cuts are as strong.

![Two panels. What a swap at a wall does: the power that circles round the electron's end moves to the other wire and circles the same way. What the electron needs: it circles one way in wire 1 and the other way in wire 2, and it has to pass from the one to the other](2026-12-23_spherical-voxel-working-scripts/swapped-wires/swap_keeps_the_whirl.png)

**Whose choice.** Question 257 was my recommendation. It takes up *Grant*'s "what if the bonds are fixed orientation/phase, and they remember the twist, but converge with 2 full rotations?" (typed 18:39Z on the 25th). Asked by the coordinator whether to put everything on this test and on the electron's weight, *Grant* wrote "Yeah let's narrow down" (03:21Z).

**Words.** *End, wire, cut, price, balance:* as in section 9PG. *Whirl:* the sense in which an end's power circles round it, given by its line and its partner line together: right-handed in wire 1 and left-handed in wire 2. *Swap:* a wall that hands wire 1 on to wire 2 and wire 2 on to wire 1, as a transposed line does. *Exchange:* any lossless part between the two wires. *Push:* how hard two ends in a wire push each other, 1/137 for light. *Like signs, extra minus:* opposite ends cross as ends do, or with a minus. *A light electron alone:* four levels at rest whose energy grows in a straight line with the wave number, and nothing else as low.

## 1. In short

- **No. A swap at every step does not tie the electron's two wires.** It carries the end to the other wire and leaves its whirl as it was. The electron needs a right-handed end in wire 1 to become a left-handed one in wire 2. That is a proof, for any foam, any number of wires, and transformers too.
- **What a swapped net has instead is two kinds of electron,** one for each whirl, exactly alike. Nature has one. With two, helium's lowest shell would hold four electrons and not two.
- **I take back my first look** (section 9PH). The one light electron at a price of 1.91 steps came from a slip in my table. Done right it is gone, and the 4,400 J with it.
- **Parts that do turn the whirl exist. Every one of them has a gyrator in it.** With lines and gyrators alone the electron's two spin states then part at the first seam. They are measured to be alike.
- **One light electron can be written down with such parts,** on the ordered foam (found by another thread, not by me). But two signs have to be put in by hand: the one that keeps spin up and down alike, and the one that makes electron and positron odd in a mirror. Those two are what the swap was meant to explain.
- **So two wires no longer explain anything about the electron that has not been put in.** Nothing that both share ties them (section 9PH), and no swap does. I would drop them as the electron's home.

## 2. What I take back

Section 9PH's first look let every step swap the wires and found one light electron. The table for it was section 9PG's with the steps that keep the wire left out. But a cut, one step across a wall and one along a seam, passes over a place on its way. In that table the place lay in the wire of the ends. If every step swaps, it lies in the other wire.

| Kelvin's foam, at rest, extra minus | Prices at which something is light | How the energy grows |
|---|---|---|
| as I had it | 1.67 and 1.91 steps, four levels each | straight, speed 0.27 and 0.39: a light electron |
| as a swap asks | 0.03 to 3.43 steps, eight prices, four or eight levels each | with the square of the wave number: none |

"Document the key vacuum framings" found the slip, and my own run confirms it (sw_slip.py). The table has a deeper fault as a picture of a swap: its steps turn the whirl over, and a swap does not.

## 3. The proof

*By hand, mine; found by "Document the key vacuum framings" on its own as well.*

1. An end carries a whole number $q$ of its line and a whole number $m$ of its partner line. Its whirl is the sign of $q\,m$.
2. A lossless part between wires keeps $q\,m'-q'\,m$ for any two ends. If it did not, one end carried round another would come back with a shifted phase (*standard*).
3. A swap or a transformer sends lines to lines, $q\to Pq$. Step 2 then fixes what it does to partner lines, $m\to P^{-T}m$. So $q\cdot m$ stays, whatever $P$ is and however many wires there are.
4. The electron's two states are an end with $q\,m=+1$ in wire 1 and its image in a film run backwards, $q\,m=-1$ in wire 2. **No swap and no transformer leads from the one to the other.**

*In motor words:* a transposition moves both conductors of the pair together. The power that circles keeps its sense. To turn it round, one of voltage and current has to change sign and the other not. A film run backwards does that. A swap does not, and swapping two leads of a three-phase motor is no parallel, since that changes which phase comes next.

**Check** (sw_maps.py): 744 swaps and transformers with whole numbers up to 6, none turns up into down.

## 4. What a swapped net is like

- **Two copies.** The whirl is kept everywhere, so ends of the one whirl and of the other make two tables, exactly alike. In each alone there are as many left halves as right ones (*standard* for nets). So whatever is light in such a net comes twice.
- **Nothing is light at rest on Kelvin's foam** (sw_onewhirl.py). Over all prices the least weight is 0.33 steps if an end is odd in the two wires and 0.65 if it is even. On two foams without order it comes down to 0.0005 to 0.002 steps, a single pair of levels each time, twice over.
- **On nets where an even number of voxels meets round every ring a swap does nothing at all** (*by hand*). Call the voxels black and white by turns. Wire 1 in the black ones and wire 2 in the white ones are then a net of their own. So it is with cubes and with the four-port nets, diamond and srs, whose rings have six and ten. *Bonds that close only after two rounds need rings of an odd number, as foam's seams of three.*

## 5. Parts that do turn the whirl

**All of them have a gyrator,** a part in which the voltage on one side drives the current on the other. There is one family, with one whole number $t$: $q_2=-(1+t)\,q_1+(2+t)\,m_1$, $m_2=t\,q_1-(1+t)\,m_1$. Two members stand out. *Line for partner line* ($t=-1$). And *go and return exchanged, where each partner's end also lays two units of line* ($t=0$).

**With lines and gyrators alone, up and down part.** *By hand; read and made stricter by "Document the key vacuum framings".* Once every wall turns up into down, nothing that the net keeps tells the two apart. Three walls round a seam make one crossing, so an end that goes round a seam comes back as its own opposite. What is left to tell up from down is which way round a seam the gyrators' line runs, and the seam's own coil turns the one way into the other. Counted in lines all coils pull the same way, so the lowest state is single (*standard:* Perron and Frobenius), on any foam, at any push, with further coils too.

| Lines at one corner, counted whole (sw_corner.py) | push 0.035 | 0.14 | 0.8 |
|---|---|---|---|
| Kelvin's foam: the two part by | 2.28 hops, 1,030 J | 0.53 hops, 240 J | 0.09 hops, 42 J |
| 80 corners of two foams without order, middle and range | 930 to 1,170 J (70 to 2,460) | 230 to 280 J (15 to 670) | 40 to 49 J (3 to 118) |

For two directions fixed in the sky an electron's up and down are measured alike to $2.4\times10^{-41}$ J (section 9PE).

**Put the missing sign in by hand,** so that a film run backwards twice counts minus. Then up and down stay alike, and it depends on a second sign, how opposite ends cross:

| Which steps swap | Opposite ends cross | A line turned round twice | Electron and positron in a mirror | Kelvin's foam (sw_signs.py, sw_twos.py, sw_alone.py) |
|---|---|---|---|---|
| walls only, or seams only | as ends do | plus | even. *Wrong* | nothing light at rest or at three other special waves, 90 choices of strengths |
| | with an extra minus | minus. *Wrong* | odd | 815 balances; all 189 light ones have eight levels, two electrons at once, none at rest |
| every step | as ends do | plus | even. *Wrong* | nothing light at rest, 25 choices |
| | with an extra minus | plus | odd, as measured | **one light electron alone at rest in 17 of 25 choices,** if the pair's two ways weigh unlike |

- *Why twos* (*by hand,* read): if a film and a turned-round line both count minus twice, four levels can meet at nought but have no weight that a price could set. A weight takes eight.
- *Why even is wrong* (*by hand,* read): what one light electron changes is a winding number that is odd in a mirror. A foam that has no hand keeps it at nought.
- *The last row is the finding of "Document the key vacuum framings".* A pair can be made with the line first or with the partner line first. I had weighed the two alike. Then they cancel exactly, at every wall that stands halfway between its two voxels, and an end and its opposite are not tied at all. They weigh alike only if line and partner line are equally stiff. I repeated it with my own table. Without order it is open: on two foams of 16 voxels the lightest comes near nought with either sign.
- **So hardware can carry the tie, but not explain it.** What makes this net an electron's are its two signs, and they are put in. The first asks for something at a voxel or at the end that has a state of its own. The second I can not see coming from lines at all: turning every line round leaves parts made of lines as they are, so they should pass an end and an opposite end alike (*by hand,* not read by anyone).

*Not worked:* line for partner line on a net that is its own partner net, as cubes are. On foam it puts line ends at corners in the one wire and in voxels in the other. The wires are then unlike, and they may differ by 1.6 parts in $10^{17}$ (section 9CR).

## 6. What this leaves of the two wires

| What could tie them | Does it? | Where |
|---|---|---|
| nothing, two loose wires | no | section 9PH |
| a part both share | never with the right sign, by a proof | section 9PH |
| limited room in a voxel, a voxel that turns along | not where it was asked for | section 9PH |
| a swap at every wall, or at every step | no, by a proof | section 3 |
| an exchange with a gyrator | with lines and gyrators alone up and down part | section 5 |
| the same with two signs by hand | yes on the ordered foam, open without order | section 5 |
| a tie put in by hand | yes | section 9PG |

*What stays true:* once an end is light its magnet and its weight when pushed are an electron's (section 9CR). That holds for any light pair of halves and does not hang on the wires.

## 7. Energy ledger

At $3.5\times10^{-29}$ m, one step taken as one hop, 452 J.

| What happens | Energy in | Stored | Energy out | The gap, and who pays |
|---|---|---|---|---|
| an end crosses a plain swap | its own | nothing | the same | **no gap.** Alike wires send nothing back |
| an end at rest in a plainly swapped net, Kelvin's foam | its price, 3.54 steps, 1,600 J | 0.33 steps, 151 J (770 J with steps strong enough for light's speed) | 1,450 J, won back by its moves | **not paid.** An electron keeps $8.2\times10^{-14}$ J, and nothing takes the other 151 J away |
| spin up against spin down, lines and gyrators alone | 42 J at a push of 0.8, 240 J at 0.14 | the same, in the dearer state | the same, if it goes over | **measured none,** to $2.4\times10^{-41}$ J. Nothing found makes the two alike |
| a light electron with both signs by hand (seams 3 times as strong as walls) | its price, 1.32 steps, 600 J (1,900 J at light's speed) | $8.2\times10^{-14}$ J | all the rest, won back by its moves | **the match is set by hand,** as in section 9CR |
| my first look's 4,400 J in and back | | | | **void** |

## 8. Which rule acts where

| Rule | Where it acts | Put in or comes out |
|---|---|---|
| a swap keeps the whirl | one end, at any crossing | comes out, from ends being whole and parts lossless |
| what is light comes twice | the bulk of a swapped net | comes out |
| up and down part | round one seam | comes out, for lines and gyrators alone |
| the film's minus, the extra minus | every crossing | put in |

## 9. Who has read what, what this does not show, and next

- "Document the key vacuum framings" found the slip and the proof of section 3 on its own, read section 5 twice, gave the strict reason why up and down part, and found the hole in what I first wrote about the last row. "Find where spin and exclusion originate" listed which numbers the exchange with two units keeps: up and down carry the same, so pairs could hide their far push without parting them. *Nobody has checked the whole.*
- That no hardware can tie two wires is not shown. A part with a state of its own, which counts minus when a film is run backwards twice, could. But then the electron's two states sit in that part and not in the wires.
- Wires that are not alike, foams that move, three or more ends at once.
- **Lesson, mine:** a quick look with no fixed line and no second reader should not have gone to *Grant* as a lead.
- **Next** (the coordinator's pick of 03:49Z, not *Grant*'s): the other reading of *Grant*'s bond, one that turns the end itself by half a turn at each wall, with its two states from a row of voxels that carry one whole unit each (sections 9CB and 9UB, question 255). Lines first.

## 10. Sources

*From the branch:* sections 9CB, 9CP, 9CR, 9PE, 9PG, 9PH, 9UB.
*Opened today, by a page reader:* the encyclopedia page on the gyrator: "passive, linear, lossless, two-port electrical network element" that "couples the current on one port to the voltage on the other and conversely", proposed by B. D. H. Tellegen in 1948.
*Standard, from memory:* the transposed line; that lines and partner lines come in pairs with $q\,m'-q'\,m$ whole (Dirac, Schwinger, Zwanziger); that a film run backwards twice counts minus for a half unit and then keeps levels in pairs (Kramers); that a net has as many left halves as right ones; Perron and Frobenius on tables without negative weights; two electrons in helium's lowest shell.

Scripts and outputs: `research/2026-12-23_spherical-voxel-working-scripts/swapped-wires/` (sw_all.sh runs all of it, two minutes on four cores; run twice, 707 numbers alike to $10^{-10}$).

Nothing here is a ruling.
