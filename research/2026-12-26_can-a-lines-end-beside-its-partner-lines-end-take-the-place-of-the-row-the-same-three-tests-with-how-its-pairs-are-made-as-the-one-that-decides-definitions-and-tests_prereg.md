# Can a line's end beside its partner line's end take the place of the row of voxels? The same three tests, with how its pairs are made as the one that decides. Definitions and tests

**Date:** 2026-12-26, 07:08Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine* and un-audited. Two lines, Q2098 and Q2099. **Neither is worked by script at this commit;** section 4 says what I have by hand. Paper only: lowest states of small pieces, levels of tables of numbers. No engine, nothing followed in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the end of a line of the second kind with an end of its partner line beside it (section 9CN of the living document), here called a double end. *Where:* a double end is local; what fills the vacuum is a matter of the bulk. *How fast:* at rest. *How strong:* whole units. *Depends on our net:* the numbers do, the rule in section 4 does not.
**Inputs, named as Grant's ruling asks.** Planck's constant. The electron's weight, a measured number since 04:27Z.
**Put in by hand:** the second line and its partner line; Kelvin's foam, as the best case; that the vacuum is filled with pairs of double ends of one sign, which is what brings exclusion.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *By hand*: worked on paper before this commit. *By head*: an estimate.

## 1. What was asked

A row of voxels gives the electron half a unit, and on a foam it asks for exclusion, but nothing supplies exclusion (section 9PJ and question 154). The coordinator, 06:45Z: put the double end through the same three tests, "with lines fixed beforehand, and stop as soon as one fails". *The pick is the coordinator's, not Grant's.* The tests, as the coordinator told *Grant* at 04:28Z:

1. the half unit travels with the electron,
2. one light electron comes out, with a matching positron,
3. two electrons can't share a place.

## 2. Words, defined

- **Double end:** a line's end in one of the four voxels round a corner that holds an end of its partner line. Its half unit points to the side to which the line's end *leans*, seen from the partner's end.
- **Electron, positron:** double ends that also end a line of light, minus or plus. The *filling* consists of pairs of double ends of one sign, minus with plus, so that light does not notice it. In it a double end and its opposite count as the same thing.
- **Pair, plain or half-turned:** two half units make nought together in two ways. *Plain:* they cancel wherever the two sit. *Half-turned:* the same with one of them turned by half a turn about the line $n$ from one to the other, $\sigma\cdot n$. On one place there is no $n$, so only the plain way is left.
- **Plain part:** the share of the plain way in a given pair, from 0 to 1.
- **Price, step, light, at rest:** as in the test note on the row. *Light:* the lowest level at rest can be brought to nought by the price alone.

## 3. What is known already

- **Test 1 is passed under a condition** (sections 9CN and 9CO). On Kelvin's foam the two states are alike at every corner and stay alike from hop to hop. In a foam without order that stands still they are 0.7 to 2.2 hops apart, and no size of voxel saves it. A quiet liquid or good order passes. *So Kelvin's foam is the best case, and I take that.* A row needs no such condition.
- **Test 3 is passed** (section 9CN): a swap of two double ends counts minus, exactly so where the vacuum is filled with their pairs.
- **Test 2 has not been looked at.** Section 9CN says that a double end by itself is heavy. For the relative with *two* wires it is known (section 9PG): if both ends of what fills the vacuum sit in one place or one step apart, no light electron comes out at any price.
- *Standard:* a vacuum in which pairs of such charge-and-pole things are gathered is a known kind (oblique confinement, 't Hooft 1981). Pairs made of a plain and a half-turned part at once are known from metals without a center of symmetry (Gor'kov and Rashba 2001).

## 4. By hand, before the lines were fixed

- **The filling has a hand.** A mirror turns a partner's end into its opposite and leaves the line's end as it is, and so does a film run backward. Each by itself turns pairs of like sign into pairs of unlike sign. Only both together, all turns, and a swap of all charges leave the filling as it is.
- **So nothing forbids either way of making a pair.** What is left asks only that the plain and the half-turned part be real against each other. For a row of voxels each wall has a mirror, and it forbids the plain part. That is why the price alone made the electron light there.
- **Price and plain pairs add at a right angle.** At rest the half-turned parts from all sides cancel, and an electron's level is $E=\sqrt{(\text{price}-\text{steps})^2+(\text{plain pairs})^2}$. In words for an engineer: it is an AC bridge with two parts a quarter turn apart, and one knob nulls only one of them. **The least weight is the plain part.** To null both takes a second number set by hand.
- **How a pair is made** (*by head*). Put two partner's ends at the two ends of a seam. Round the seam itself no phase is left, since the two cancel there, so both line ends are best off on the three voxels round the seam. Each then leans to the other's side. Two half units that point at each other are half plain and half half-turned. So I expect a plain part near one half.

## 5. The lines, fixed before either is worked by script

- Q2098: "two double ends side by side: on Kelvin's foam the plain part of their lowest state lies between 0.3 and 0.7 in each of twelve cases: partner's ends at the two ends of a seam, with the line ends free on the five voxels round them (walls alike or by area, line ends that may or may not share a voxel); and line ends in the two voxels of a wall, with the partner's ends free on the corners of both (large or small wall, and pushes between the partner's ends that cost 0, 1, 5 or 20 crossings when both are on one corner)"
- Q2099: "no light electron: on Kelvin's foam, with double ends and their opposites, plain steps of 1, half-turned cuts at the walls of 0, 0.5 and 1, and a filling made as in Q2098 or on one place, of strength 0.1, 0.3 and 1, the lowest level at rest over all prices never comes below 0.9 of the filling's strength; with the plain part taken out by hand it comes to nought at one price"

**What decides.** If both hold, the double end fails test 2 on the best foam there is for it, and I stop. If in even one case the plain part is under 0.01, a light electron is possible there without a second number, and I go on.
*Could hardly fail,* if the hand work is right: Q2099, once the plain parts are known. *Open to me:* Q2098, above all with partner's ends that push each other hard.

## 6. What it can not show

Why the vacuum should be filled with such pairs, or what holds a pair together: in plain foam nothing does (section 9CN). A filling that is half-turned only, put in by hand, is not ruled out by this; it would need a reason. Foams that move.

## 7. Sources

- Sections 9CN, 9CO, 9CP, 9PG, 9PJ and 9CU of `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`.
- 't Hooft, Topology of the gauge condition and new confinement phases, Nucl. Phys. B 190, 455 (1981), and Gor'kov and Rashba, Phys. Rev. Lett. 87, 037004 (2001): *from memory, not opened for this note.*

## 8. Added 07:13Z: Q2098 fails, so I go on, with two more lines fixed before they are worked

**What came of Q2098** (07:10Z). Seven of the twelve plain parts lie between 0.48 and 0.63, as I expected. Three lie higher, up to 0.96: partner's ends that push each other hard. **And two are nought:** partner's ends at the ends of a seam with line ends that may not share a voxel. By my own rule in section 5 I go on.

**What those two are, by hand.** Their state changes sign when the plus and the minus of light trade places. All the others stay as they are.

- *Two half units that make nought and point nowhere are always even under that trade,* since double ends exclude each other: the plain way is even in the way from one to the other, the half-turned one is odd, and both come out even under the trade. So in a vacuum that points nowhere, a liquid for one, an odd pair can not be the filling at all. On Kelvin's foam it can, since the foam itself has directions.
- *What an odd filling does at rest* (by hand, from the turns of the foam and the swaps of charge): it makes no plain pair, and it does not tie a double end to its opposite either. The price alone can then make an electron light. But a double end and its opposite come down together, and they carry the same light charge. **That is two alike electrons and not one.**

**What I had left out.** A filling needs something that draws like ends together (section 9CN found nothing that does), and I had asked only for pushes. *By hand:* if a strong draw puts both line ends on one voxel of the seam, or both partner's ends on one corner of the wall's rim, the plain part is $\cos^2\theta/(1+\cos^2\theta)$, with $\theta$ the angle at which one double end leans off the way to the other. That is 0.10 for an even corner's seam, 0.37 for a large wall and 0.44 for a small one.

- Q2098b: "with a draw in place of the push: when two line ends on one voxel, or two partner's ends on one corner, are lowered by 1, 5, 20 and 1000 crossings, the plain part of the lowest state is between 0.05 and 0.55 in all sixteen cases (seam with walls alike, seam by area, large wall, small wall)"
- Q2099b: "two and not one: with the odd fillings of Q2098, on Kelvin's foam, what the turns and the swaps of charge allow at rest has neither a plain pair nor a tie between a double end and its opposite; at the price where levels come to nought there are eight and not four, for every strength of the filling and of the cuts from 0.1 to 1"

**What decides now.** If both hold, every filling made of such pairs fails test 2, in one of two ways: a rest that the price can not take away, or two electrons. If a plain part under 0.01 turns up with an even pair, a light electron is possible, and I go on.

## 9. Added 07:16Z: Q2098b fails in one case of sixteen, and one more line, fixed before it is worked

**What came of Q2098b** (07:15Z). Fifteen of the sixteen plain parts lie between 0.09 and 0.49, as said. In one, a seam with walls by area and a draw of 1000 crossings, the plain part is nought, with a pair that is *even* when light's plus and minus trade places. By the rule in section 8 I go on.

**What it is, by hand.** That state changes sign under the half turn that swaps the pair's two ends. So there are four kinds of pair: even or odd under the trade of light's signs, and even or odd under that half turn. Only a pair that is even under both has a plain part that adds up at rest.

**One proof for the other three** (*by hand*). A filling that changes sign under one of these is still an even vacuum, if the change of sign is taken along by a change of names: a quarter turn of phase for each double end, and the opposite quarter for its opposite. At rest a plain pair of two double ends, and a tie between a double end and its opposite, both change sign under that change of names, and under nothing else that goes with it. So neither is allowed. *A double end and its opposite stay apart and alike, and come down together.*

- Q2099c: "four kinds of pair: at rest, on Kelvin's foam, a filling that is even both under the trade of light's signs and under the half turn that swaps a pair's ends allows a plain pair and a tie; each of the three other kinds allows neither, so that at the price where levels come to nought there are eight and not four"

If this holds, no filling made of pairs of double ends that leaves all turns of the foam as they are gives one light electron by the price alone, whatever pushes or draws.
