# Independent check of the step "grip" (Q816 to Q824)

Checked 2026-12-25. Order kept: test note, own work and own verdict (`own_verdict.md`), saved scripts, result note, page.
One addition to `own_verdict.md` was made after the saved ring script was read. It is marked there.

## 1. What I ran

Own code, from scratch, in `own/`:

| file | what |
|---|---|
| q816.py | sideways answer of the filled sea by a sum over wave numbers; ripple of period 3 with the count by the plaquette method; family sum |
| q818.py, q818b.py, q818c.py | the weak twist on the pi-flux cubic net, sides 6, 8, 10, 12; lump centred between voxels, off centre and on a voxel; two profiles; two ways to go from rest to once round; the opposite twist; two lumps that do not wind |
| q819.py | ways to end together (weights and explicit projectors), plain terms for N = 1 to 13, sets of charges |
| q821.py | the node on one voxel, 65,536 states, built from the strand-even form |
| q822.py, q822n.py, q822_8.py, q822_8s.py | rings 4, 6, 8 with both ways to close the ring; every sector on 4 |
| flipped/gr_ring.py | the saved ring script with only the sign at the seam changed |
| q823_824.py, extras.py | proton life, sheets, the Z's pulls, the long-reach counterexample |

Saved scripts rerun as copies in `rerun/`: gr_count, gr_node, gr_light, gr_check, gr_ring (`all 4`, `all 6 1`, node 3 on 4 and 6), gr_twist 8, 10, 12, and the 8-voxel ring at node 2 (see the end). Compared field by field with `own/cmp.py`. gr_picture and gr_mknote were read, not run.

## 2. Line by line

**Q816. Confirmed.** Translation: a two-band Weyl metal with one pair of nodes at +-K, sigma_xy = (e^2/h) 2K/(2 pi d), light's plane turns by Z0 sigma/2 = alpha K/(pi d). Own ratios to the formula .9991, .9999, 1.0000. Against the sky 6e52 to 2e53. The ripple opens a gap of w at first order (.97 w at w = .05) and the filled bands keep one whole unit per three voxels for every ripple I tried up to .8 hop; at 2.5 hops the unit is 2. Family sum nought, if every wave has the same K to about one part in 10^53.

**Q817. Confirmed, arithmetic.** 1 : 1.9987 : 2.9947, 3.47e9 sheets, 161 GeV.

**Q818. Confirmed as a count of crossings told apart by hand.** Two levels of one hand up and two of the other down on 8, 10 and 12, the reverse for the opposite twist, none for lumps that do not wind. It does not depend on where the lump sits, on the profile or on the path. The levels do not cross on the net: own half miss .0095, .0007, below .0001 (my profile), saved .0165, .0022, .0002. The result note says so. Three things to know:
- Equal numbers up and down cannot fail: the net has a sign that sends every level to its opposite, and every level comes twice.
- "Taken slowly" is wrong to the letter. Slower than the miss, the levels turn back and nothing changes hand. The miss has to go to nought first.
- "Hop" in the table is twice the hop of section 9H and of the rings in the same note (the script puts one half on every contact: .663 is 1.326 hops of 9H). And .0165 is the distance to the middle; the two hands miss each other by .033.

**Q819. Confirmed, counting.** Own projectors: strands told apart have 1, 4, 25 ways for n = 2, 4, 6. One way only if the ending is unchanged by every turn among the strands. Permutations alone leave two for n = 4. The scripts mean the first.

**Do the counts really pick three?** Yes as the *least*, under these assumptions, and it is not the only one:
1. the electron's strand has the share -1/2 (put in);
2. every strand is one pair of labels with spin one-half (put in);
3. the count is even (Witten) and the shares add to nought (the label-label-charge count);
4. all partners alike. This one does the most. Without it 4 strands are still the least (two strands always pair, whatever their shares), but 444 sets in twelfths pass, and the charges 2/3 and -1/3 are not fixed;
5. no other kept count. If the number of electrons or of partners were kept by itself, the plain term at N = 1 would be forbidden;
6. least number wanted. 5, 7, 9 pass as well.
For N = 1 the plain term is the only thing against it: every count cancels, since the two strands are one ordinary pair. The two-wave node is that same plain term, so it is not a matter of taste.
With light's cubes asked of the labelled waves alone (section 7 of the note) the only N that passes is 1, not 3. With the unlabelled waves of the other hand added every odd N passes. The note has this right.

**Q820. Confirmed, arithmetic.** Loads 8 and 20; 8/3 and 97/36. The least load is convexity and cannot fail.

**Q821. Confirmed.** Ground -17.6635 = -sqrt(312), single, unchanged by all turns to 4e-16; next +2.8147 (six states: two waves on two strands); one wave +4.4143. In units of the largest term 1.41 and 2.21.

**Q822. Confirmed.** Same numbers as saved, to all digits, with my own code on 4 and 6 voxels for the saved closing. That closing (minus for 4 and 8, plain for 6) has no wave at a quarter turn, while the test note says each strand "has one wave each way, a quarter turn a voxel forward or back". I closed the ring as the words say as well (own code; the saved script with the sign turned gives the same):

| node | least cost on 4, 6, 8, saved seam | least cost, seam as described |
|---|---|---|
| 2 | 1.555, 1.190, .938 (6 to 8: -21 per cent) | 1.147, .931, .844 (-9.3 per cent) |
| 4 | 2.918, 2.928, 2.929 | 2.974, 2.931, 2.929 |

Ripples at node 2, square of the share, 8 over 4: saved seam filling .603, odd between strands .40, hops .553; seam as described filling .484, odd .68, hops .63. So with either seam node 2 misses the line, but for different clauses: the least-cost clause passes with the one and fails with the other. "Fails at two hops" stands; "the least cost still falls by 21 per cent" is a property of the seam. The note's reading ("at two hops these rings cannot say") is right for both. At four hops nothing changes. The choice of seam is told in neither note.

**What the node lines do not show.** One voxel has no hand. The ring has four waves each way and the node stops all eight, the left ones with the twins. "It works" means "it closes everything on the strand".

**Q823. Arithmetic only.** The 6.4 TeV limit needs a light enough right half of the neutrino. The table says so, the frozen line does not. Sources not opened: arXiv is blocked here.

**Q824. Confirmed, arithmetic.** 1.18e-8 and 4.7e-9; 5.9 and 6.2 sheets; 3e18 years at full strength.

## 3. The theorem of the twins

By head, for this project's kind of net: one step is U = S D(k), S a fixed table that keeps the label, D one phase for each contact. Neither factor winds, so in each label the number of right waves less left waves is nought, along a line and for the hands in three dimensions. That confirms the claim for nets with these conditions: the voxel keeps the label by itself, contacts join neighbors (short reach), the table is fixed (each wave alone, no node), and the net repeats.
The test note names the first. The headline of the result note drops it: "On any net with fixed answers a labelled wave comes in both hands", and the title says "Every left half then brings a right-handed twin". Counterexamples: a label spread over voxels (the project's own next step, Q825 on, finds no twin), and hops that fall off as one over the distance (own/extras.py: one wave one way only). The page has the first condition ("a tag that sits on single places") and not the other two.

## 4. Is the node of Eichten and Preskill's kind?

In kind, yes: a strong contact term of several waves that keeps what is gripped, breaks the counts that the weak twist breaks, and gives weight with nothing in step. Not in detail (from memory, sources blocked): their paper used grand-unified sets (one of ten and one of five, or sixteen), and told light waves from heavy ones by wave number, not a term made of three quark strands and one lepton strand. That term on one wall is Creutz, Tytgat, Rebbi and Xue, 1997. So "the node itself: Eichten and Preskill proposed it in 1986" credits the wrong paper for the term.
What the note leaves out: the very model of 1986 was searched in the early nineties and gave no single-handed waves (Golterman, Petcher and Rivas; from memory, and the project's own next note says the same: "searches of 1992 to 1994 found no such phase, or the doubled waves back"). Here it only says "divided".

## 5. What is left out of the weak force

The Z does not occur once in the result note, in the test note or on the page. The Z takes hold of a wave by label less .231 times charge: -.269 for the electron's left half, +.231 for its right half. The right half feels 86 per cent of the left one's pull and takes 43 per cent of the electron's share in Z decay. So "leave the right-handed one alone, as the weak force does", "the weak push takes hold of a label" and the page's "the weak force grips that tag. The right one has none" hold for the W only. The page's line under "What is measured" says it right ("the kind that turns an electron into a neutrino"). The page's "gripped by its charge alone" is right to the letter, since the Z's pull on a right half goes with its charge, but nobody would read it so.

## 6. Faults

- **F1, medium.** Title and "In short": twins on "any net", without "if every voxel keeps the label by itself" (section 3).
- **F2, medium.** "Doing without a label is out": light rules out hands apart by wave number only for an electron alone. Section 3 of the note itself shows a family that leaves no turning, and sets it aside with "so it leads back to a label", which is a likeness of two sums (both are the sum of 2y) and not an argument. What truly stands against it is that nothing there would turn an electron into a neutrino.
- **F3, medium.** "It fixes the partners' charges at 2/3 and -1/3. Those are the quarks", and the title's "asks for quarks": only if all partners are alike. The headline does not say so, and the note's own section 5 has another set that passes.
- **F4, medium.** The Z is missing (section 5 above), in the note and on the page.
- **F5, medium.** "On rings it works": the ring and the voxel close both hands. No line tests hiding twins and keeping the left half. "Not shown" two bullets later covers three dimensions only.
- **F6, medium.** "Closer than 5.4e-32 m. Section 9DD came to 5.9e-32 by another road." It is the same road. The script of 9DD (`partner/pa_check.py`, line 90) has the same formula, the same life and .11 in place of .13 GeV^2; sqrt(.13/.11) = 1.087 is the whole difference. And with the growth that the note uses for the strength it is 3.4e-32, which is in check.json and not in the note.
- **F7, medium.** Page: "The weak force only adds up if the electron comes with a neutrino and with quarks in three colors." By this step it also adds up with one, five, seven or nine partners, and with a whole-charge set. True for quarks that have 2/3 and -1/3 as measured; "only" is too strong.
- **F8, medium.** Eichten and Preskill credited with "the node itself", and the failed searches of that model not mentioned (section 4).
- **F9, low.** Seam of the ring not told, other than the test note's words; the 21 per cent at two hops hangs on it (9 per cent with the seam as described). The line fails at two hops either way.
- **F10, low.** Two sizes of "hop" in one note, "miss each other by" is half the miss, "slowly" (Q818).
- **F11, low.** The saved "miss: 0.0" of the 8-voxel rings is a cut-off of a rounding error (single precision, max with nought), not a test that the state has settled.
- **F12, low.** Page: "On any grid, a tag that sits on single places brings extra waves": short reach and "each wave alone" missing.

## 7. Verified directly, and only inferred

Directly, with own code: Q816, Q818, Q819, Q820, Q821, the rings of 4, 6 and 8 at nodes 2 and 4, Q817 and Q824 as arithmetic, light's cubes, the Z's pulls.
Only by rerun: the hops' ripple, the ring at node 3.
Inferred: that any of this says something about hiding twins alone in three dimensions. Nothing here tests it, and the note says so.
Not checked: every published figure and quotation (arXiv blocked; another checker has them), the living document, the picture.

## 8. Reruns, last state
- gr_count, gr_light, gr_node, gr_ring (all 4; all 6 1; node 3 on 4 and 6), gr_twist 8, 10, 12: every saved number comes out the same.
- gr_check: the same, but for the 22nd and 23rd of 24 levels on the ring of four at node 4 (-12.64 against -13.44). That is the sparse solver missing copies of an equal level from a random start; the lowest levels agree to all digits. Harmless.
- gr_ring 8 2 0000 (514 s) and 8 2 1100: the same to the last digit. Sectors 8 2 1000, 8 3 and 8 4 of the saved closing: not rerun. Own code on 8 voxels, seam as described: node 2 all five kinds of change (.844, .975, 1.676, 1.966, next of the same kind 1.285), node 4 the two cheapest (2.929, 3.241).
- Saved ring script with the seam turned, node 3 on 8 voxels: filling .50, odd .56, hops .54 of the value on 4.
- arXiv could not be opened from here (blocked by the network settings), so what is said of papers in sections 4 and 6 is from memory or from the project's own next note (results/twins.md, section 7).
- Own code on 8 voxels, saved seam, node 2: lowest level -22.7225, ripples .4107 and .0770, as saved (.4107, .0770). Stopped after that.
- Not faults but worth knowing: (a) by this step the electron's right half cures light's cubes only (-1 + 1 = 0); the label's own counts (odd number of label pairs, share -1/2) stay open without quarks, so the page's "the right half is the partner that the left half needs" is half of it. (b) A leak from a left half to its twin would weigh on the neutrino too, which has the same label: under .45 eV asks for 61 sheets and not "more than 43", as long as the twin is light. (c) Two-hop, three-hop and four-hop nodes are far above what the note's own proton limit lets stand among the light waves, so the node has to sit apart from them; that needs the coat with two faces, which no line of this step works.
