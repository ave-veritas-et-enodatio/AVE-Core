# If voxels fill space like foam: what does a whole unit on a seam come apart into, where do our four ports sit, and can the foam's 120 degrees and the three-phase 120 degrees be locked? Definitions and tests

**Date:** 2026-12-25, 18:52Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Nine lines, Q1500 to Q1508. **None is worked by script at this commit. Six of them I have by head and they could hardly fail. The risk is in Q1504 and Q1505, and a little of it in Q1506.** Paper only: counting on lists of voxels, and tubes worked exactly. No engine, nothing stepped in time, nothing weighed by chance (the random foams are drawn by chance and then only counted), no file on `main` edited, no claim minted.

**Tags.** *Kind:* counts of whole units, and marks that they leave on voxels and corners. *Where:* a rule at one voxel, and what it makes in the bulk. *How fast:* at rest. *How strong:* whole units, large signal. *Depends on our net:* no, on purpose. Every line says for which foams it is meant.
**Inputs, named as Grant's ruling asks.** Planck's constant, which makes units whole. Nothing else is measured in the lines themselves. The comparison at the end uses measured charges, the number of ways a quark comes in, and searches for loose thirds.
**Put in by hand:** that voxels fill space like foam (*Grant's* lean, not a ruling); that whole units sit on seams; that every voxel keeps its count; for Q1506 that every corner keeps its count as well; for Q1504 and Q1505 that all allowed patterns weigh the same.
**The working assumption of section 4B** (*Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one): here every voxel has a sharp count, and what the vacuum shares is on which seams the units sit. The counting holds with that assumption or without it.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Counting*, *arithmetic*: could hardly fail.

---

## 1. Whose question

*Grant*, project chat, typed 2026-12-25. 18:26Z: "well, a single voxel's rules in a silo can lead to different emergent rules in bulk, are we conflating these?" 18:34Z, asked whether voxels fill all of space like foam or are round balls with gaps, and told of two places where a three comes up without being put in, soap foam and three-phase power: "1 and 2 seemed tied, and physically intuitive to me. I'd say foam, but the spherical might be the perspective if you were inside a voxel looking out." A lean and a feeling, and no ruling. How to go at it is my choice, and *Grant* can redirect it.

It also fits what *Grant* said on 2026-12-23: the voxels are the building blocks, and the lattice of connections and nodes around each voxel is a virtual one that they leave.

**Why it matters for the electron.** So far a third had to be put in, as three strands or as room at the ports. If the bulk makes thirds out of whole units by itself, an electron with its whole charge and a quark with its third can be made of one and the same kind of unit, and nobody has to say why it is three.

## 2. Words

- **Foam:** voxels that fill space, with no gaps. **A window** is the wall between two voxels. **A seam** is the line where windows meet, and **a corner** the point where seams meet. In a settled soap foam three windows meet at every seam, 120 degrees apart, and four seams at every corner, 109.5 degrees apart (*standard*, Plateau's laws).
- **A whole unit:** one count of something that sits on a window, a seam or a corner. It can shift to a neighboring place. It is never split.
- **A voxel keeps its count:** the number of units on a voxel's own seams stays what it is. This is the one-voxel rule. *In circuit words* a voxel is a capacitor that is dear to charge by one more.
- **A mark:** a voxel whose count is one too high or one too low. The bulk makes marks out of units: one more unit on a seam gives a mark to every voxel that touches the seam.
- **The share of a mark:** the part of a unit that it holds however the units shift. If three marks are alike and make one unit together, each holds exactly a third.
- **A free number:** a set of charges for the marks that adds to nought on every unit, so that no shift can ever change it. Each free number brings its own light, with field lines that end on marks (*standard*).
- **A side** of a seam is one of the voxels around it. **An end** is one of the two corners it runs between.
- **Evenly mixed:** all patterns that keep every voxel's count weigh the same. For that there is always a local rule of shifts whose lowest state it is (*standard*, Rokhsar and Kivelson).
- **A tube:** a foam that closes on itself sideways after a few voxels and is endless along. It can be worked exactly, layer by layer.

## 3. The lines, fixed before any script

**What space does**

- Q1500: "in Kelvin's foam, in Weaire and Phelan's and in random packings three voxels meet at every seam and four at every corner; in squashed balls three at every seam and four or six at a corner; in a stack of cubes four and eight, and once its voxels are moved at random by a twentieth of their spacing three and four everywhere; a voxel has 14 windows, 13.5, 15 to 16, 12 and 6"

**What a whole unit comes apart into**

- Q1501: "with whole units on seams and every voxel keeping its count, one more unit leaves three marks in every foam that has three voxels at each seam; the marks of all voxels are alike, each holds exactly a third of a unit, and nothing is kept but the count in threes; on windows the same gives two halves"
- Q1502: "with whole units on corners the marks hold a quarter each and are all alike in Weaire and Phelan's foam and in random ones; in Kelvin's foam they come in four kinds, each kept by itself, one of each kind making a whole; that takes a foam in which every window has an even number of sides"
- Q1503: "one unit that shifts past one corner moves a third from a voxel to its neighbor, and so it gets from every voxel to every other; there is one kind of third and not three"

**Loose or held, and alike or not**

- Q1504: "in an evenly mixed Kelvin foam with one unit to a voxel, worked exactly in tubes, the price of a stray third per layer falls by at least a factor of ten from 6 voxels a layer to 12 and is below 0.01 at 12; so the thirds are loose there and nothing holds them on a line"
- Q1505: "with one unit on the corners of every voxel of Kelvin's foam the three partners of an electron are not alike; by averages an electron's voxel answers two kinds with a half each and the third not at all, where three alike partners would take a third each; in exact tubes of 8 to 12 voxels a layer the two costs that alike partners would make equal stand as 1.2 to 1.8 to one, by averages 1.5"

**Ends and sides**

- Q1506: "if every corner keeps its count as well as every voxel, exactly one free number is left in Weaire and Phelan's foam and in random ones, 3 for a corner and -2 for a voxel; so a seam's unit is neutral and shares out as a half at each of its two ends and a third of the opposite sign at each of its three sides, and there is one light with field lines in every direction; in Kelvin's foam the two ends can be told apart and there are two"

**Three phases, and our four ports**

- Q1507: "three phases a third of a turn apart cannot be handed out to the voxels of a foam with four voxels at a corner so that every seam has all three; at most half of the seams can; so the foam's 120 degrees and the three-phase 120 degrees can be locked at a seam and not in the bulk"
- Q1508: "what the earlier counts called a voxel with four ports is a corner of the foam: the net of seams has four ports at every corner, and its shortest closed ways take 4 and 6 seams in Kelvin's foam and 5 and 6 in Weaire and Phelan's, where the net used so far has 6 throughout"

## 4. How each is worked

- **The foams.** Lists of voxels in a box that repeats, each with its windows, seams and corners. Kelvin's: voxels centered on the bcc points. Weaire and Phelan's: on the A15 points. Squashed balls: fcc and hcp. Cubes: a simple stack, and the same shaken. Random: three packings of 60 voxels with flat walls around points thrown at random. Flat walls give the right lists though not the settled angles. Without a line of their own I also look at the voxels of the four-port and the three-port net, swollen until they fill space.
- **Q1501, Q1502, Q1506:** *by head.* At a corner with the voxels 1 to 4, seams run past 123, 124, 134 and 234. If every seam's marks add up to the same, 3 and 4 are alike, and so on: all four are. So all voxels are alike, three marks are one unit. For corners it is the two voxels at the far ends of a seam that are alike, and these make four kinds if the foam can be sorted so, and one otherwise. For ends and sides $2a+3b=0$ with $a$ and $b$ the same everywhere, unless the corners fall into two kinds. *The script* takes the whole list of units and voxels and reduces it to its plainest form over the whole numbers (Smith's), which leaves no freedom for a wrong guess. The number of lights is counted a second way: by how many of the rules stop being independent when a pattern becomes infinitely long, along several directions.
- **Q1503:** the seam past 123 and the seam past 124 meet at the corner 1234. A unit that shifts from the one to the other takes one from voxel 3 and gives one to voxel 4.
- **Q1504:** with one unit to a voxel every pattern is a way to cover all voxels by triples that share a seam. The number of ways per layer is the largest root of a table that goes from layer to layer. The table falls into three parts, by the count in threes that runs along the tube, and the price of a stray third is the logarithm of the ratio of two such roots. *What I expect:* if the thirds are loose, the price falls by about the same factor for every voxel added to the layer. If they are held, it stays or grows. If they have a light of their own, it falls only as one over the size. A factor of ten from 6 to 12 tells the three apart. The size of the factor I do not have by head.
- **Q1505:** the same tables for quadruples that share a corner, where each kind of voxel has its own count along the tube. The costs of having one more of the electron's kind and one less of another are fitted by a square form to the lowest parts. *By averages, by head:* a corner's four voxels stand as two pairs, each two steps apart and crosswise, one step from each other. That gives a cost of 1 for the pair that shares a square window and of 1.5 for the others.
- **Q1507:** *by head.* Any two of the four voxels at a corner share a seam there. With three phases for four voxels two of them get the same, and then only two of the four seams have all three. *The script* checks that half is reached in Kelvin's foam.
- **Q1508:** the lists.

## 5. What would decide

- **If Q1501 fails** on any foam with three voxels at each seam, thirds do not come out of the bulk by counting, and this road is closed.
- **If Q1504 fails,** thirds are held by the bulk itself, at the voxel's size. Quarks are held at $10^{-15}$ m, so that would not be the strong push either, but it would be a kind of holding that nobody put in.
- **If Q1505 fails** and the three partners are alike in the bulk, Kelvin's foam would make an electron with three alike partners with no strands put in. That would be worth more than all the rest here.
- **What speaks against thirds on seams as quarks, whatever the lines say** (*published*): every quark comes in three ways that nothing tells apart, and one kind of third has only one. And loose thirds have been looked for and not found.
- **What this can not show:** why units should sit on seams, why a voxel keeps its count, the half unit of spin, or the weight.

## 6. What is known already

That whole charges with a fixed count in every cell come apart into equal shares is known. Two cells to a unit give halves, in three dimensions as well (Fulde, Penc and Shannon, 2002; Sikora and others, 2009). Three cells to a unit give thirds in a flat honeycomb (Motrunich, 2002) and in a layer of carbon (Zhang and others, 2024). When such shares can drift away from their value, and when not, is known (Moessner and Sondhi, 2010). Four kinds of cells with all four at every corner are used for storing quantum states (color codes). The charges of Q1506 are the pattern of the grand unified theory of 1974, where the splitting into two and three is put in (Baez and Huerta give the counting). That colors and families might come from the three directions of space has been proposed before in other ways (Schmelzer, 2009, who calls part of it numerology himself). *Mine* are the seam of a foam as the place where three cells meet, the seam's ends and sides as the two and the three, and the checks.

## 7. Sources

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:5338: "**What is put in.** The three itself: the count works for any number of strands."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:5275: "The three is the"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:5337: "that third of a turn is among the strands. The three phases of a proton stand 120 degrees apart there, and in no direction in space."
- *Published,* read for this note: "endow the quasiparticles with continuously variable, generically irrational, intrinsic charges.", and for the case without separate kinds "The coarse grained intrinsic charge in such cases cannot be altered by breaking sublattice symmetries.", <https://arxiv.org/abs/1004.2154>. "gapped charged excitations that carry fractional electrical charge 1/3", <https://arxiv.org/abs/cond-mat/0210684>. "carry an electric charge of 1/3", <https://arxiv.org/abs/2410.00092>. "decays into two point like excitations with charge -e/2", <https://arxiv.org/abs/cond-mat/0211034>. "the energy cost of separating fractional monomer excitations vanishes in this liquid phase", <https://arxiv.org/abs/0901.1057>. On two kinds of mixed vacua in three dimensions, one with a light and one without, <https://arxiv.org/abs/cond-mat/0305318>. "Color code defined on a four-valent, four-colorable 3-colex in a 3-manifold.", <https://errorcorrectionzoo.org/c/3d_color>. "the subgroup S(U(2) × U(3)) is isomorphic to the Standard Model gauge group (at least modulo a finite subgroup).", <https://arxiv.org/abs/0904.1556>. Schmelzer's lattice of cells: <https://arxiv.org/abs/0912.3892>. Plateau's laws: <https://en.wikipedia.org/wiki/Plateau%27s_laws>. How many ways a quark comes in: R = 2.14 ± 0.01 ± 0.07 at 3.65 GeV, <https://arxiv.org/abs/0903.0900>, where three ways ask for a little over 2 and one way for a third of that (*standard*). Loose thirds: fewer than $1.15\times10^{-22}$ to a nucleon, <https://arxiv.org/abs/hep-ex/0209060>. "For N ≤ 4 the models exhibit a single first-order phase transition.", <https://www.osti.gov/biblio/5866743>.

---

## Addendum, 2026-12-25, 19:00Z: three phases that belong to the unit

**Fixed after Q1500 to Q1508 had been worked, and before any script for what follows.** All of Q1500 to Q1508 came out so far, but Q1503 and Q1505 say what is missing: thirds come in one kind only, and partners that are told apart by the kind of voxel they sit on are not alike. *Grant* had written that the foam's three and the three-phase three "seemed tied". Q1507 shuts one way of tying them, a phase for every voxel. It leaves another one open, and I had not seen it: **the phases can belong to the unit.** One unit on a seam is then a balanced three-phase load, with one phase to each of the three voxels around it. A seam has room for exactly three phases that way, one to a side, so the number is not put in. What is put in is that every voxel has to balance each phase by itself.

- Q1509: "let a unit on a seam be a balanced three-phase load, one phase to each of the three voxels around it, in any order, and let every voxel keep its count of each phase by itself; then on every foam with three voxels at each seam the thirds come in exactly three kinds that nothing tells apart, a voxel can hold any of them, a third keeps its phase wherever it goes, and two free numbers are left; a third of one phase pushes its like with 2 and pulls each of the others with 1, which is the star of a three-phase line"
- Q1510: "with four phases on corners the same gives four kinds that nothing tells apart on every foam with four voxels at each corner, and three free numbers in Weaire and Phelan's foam and in random ones; each of the three partners answers the electron's own push with a third, the other way; so the partners that are unlike in Kelvin's foam when the kinds belong to the voxels are alike when the phases belong to the unit"
- Q1511: "with ends and sides, and three phases on the sides, three free numbers are left in Weaire and Phelan's foam and in random ones: the two of the star, and the one of the half and the third; an end carries no phase, so nothing in the star takes hold of it"

*By head,* all three: a unit may hand its phases round in any order, so the difference between two phases is the same on every voxel. What is left is one number for each phase, and they add to nought. The pushes follow from that and from the phases being alike. *The script* reduces the whole list once more, with one entry for each voxel and phase, and one row for each order. **None of the three could fail except by an error in the count,** and that is why they are fixed as an addendum and not as a test of their own.

**One line more, 19:04Z, also before any script for it.** The ends can be treated as the sides were: a unit hands out two labels, one to each end, in either order, and every corner balances each label by itself.

- Q1512: "with two labels on the ends as well as three phases on the sides, four free numbers are left in Weaire and Phelan's foam and in random ones: the two of the star, the one of the label, and the one of the half and the third; and if each of a seam's five places, two ends and three sides, is marked or not, the 32 patterns carry just the numbers of one family of particles with their opposites, each as often as in nature, with a right half of the neutrino counted in"

*By head:* the free numbers go as in Q1509, so there are three for the phases and two for the labels, and one tie, that a whole unit comes to nought. The second half **is known, and cannot count as a success of the foam:** that five yes-or-no places, two of one sort and three of another, give one family is the pattern of the unified theories of 1974 and 1975, told in this way in arXiv 0904.1556. *What the foam would add is only where a two and a three come from:* a line in space has two ends, and in a foam it has three voxels around it. *The script* writes the family down by hand, from the tables, and compares lists.

**Nothing here is a ruling.**
