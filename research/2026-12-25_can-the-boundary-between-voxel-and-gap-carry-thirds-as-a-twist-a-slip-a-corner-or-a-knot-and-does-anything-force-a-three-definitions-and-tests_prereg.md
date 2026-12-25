# Can the boundary between voxel and gap carry thirds, as a twist, a slip, a corner or a knot, and does anything force a three? Definitions and tests

**Date:** 2026-12-25, 00:16Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Twelve lines, Q700 to Q711 (this lane keeps the Q700s). **None is worked by script at this commit; section 9 says what is expected by head.** Paper only: levels of fixed media, static sums, counts, arithmetic on measured values. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the quark's thirds of a charge. *Where:* the boundary between voxels and gaps, one layer of voxels, and closed lines. *How fast:* at rest, and read slower than the medium's own rate. *How strong:* which side a unit sits on is large signal; the waves on it are small signal. *Depends on our net:* Q700 and the shape of the layer in Q703 do. Q709 is about every medium that repeats.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, the unit of charge.
**Put in by hand:** exclusion's sign, a half-full sea, a grain finer than a voxel (Q700); that a medium can settle with its units on either side of the boundary (Q703 to Q705). "Voxel" and "gap" are only the names of the two sides. Nothing is claimed about what is inside a voxel.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, typed, 2026-12-24, 23:41Z: "Yes", to this question: "can the voxel and gap boundary carry a twist that steps by thirds, and does anything force thirds?" Then, while this note was being written:

- 23:51Z: "If the twist are over more than one voxel, it could have effective thirds right?"
- 23:53Z: "I bet topological knot theory and the work in Ave core around protons could help"
- 23:59Z: "Right, we need the knots to be topologically and geometrically justified"
- 2026-12-25, 00:00Z: "Wouldn’t “flux saturation” but if the surface/wave be the threading justification? If it’s perfectly collimated flux because that’s all that can fit…"

None is a ruling. From earlier the same day (10:23Z), on the odd port: "3 ports map to 1? Like Kirchhoff current law".

**What counts as forced.** AVE-Core's June and August notes already show that a share of one part in $N$ works for every $N$. So a three that is put in, or read off the proton, does not count. A three counts if it comes out of something that was not chosen for it, and if the same test gives another number where the circumstances are other.

**What AVE-Core has** (section 11 quotes it): thirds of a charge from an angle of 0, a third or two thirds of a turn, with the three named as fed in; charge as a whole number of windings; the proton as three Borromean rings and as a (2,5) winding, the electron as a plain ring and as a (2,3) winding; the neutron as the proton with the electron's ring through its middle. In August Grant asked whether a loop's two ports are why it takes at least three, and the check of the same day found that it does not follow.

## 2. A twist, and what it can do

The *twist* of a state is the angle $\theta$ that ties charge to magnetic flux (Witten 1979; in circuit words a gyrator sheet). Only its step $\Delta$ across the boundary shows, and whole turns do not count. Every whole fluxoid $h/e$ that goes through pulls $\Delta/2\pi$ of a unit of charge onto the boundary. So a step of a third of a turn would do for a third of a charge, if flux went through and did not come back.

- *Standard:* a turn or a mirror of a repeating medium, or running time backward, leaves the twist as it is or reverses it. So symmetry marks out a step of nought and of half a turn, and never a third. A third with time running either way needs a medium that already has loose thirds in it (Swingle and others; Maciejko and others).
- *By head:* the electron on the boundary weighs $\cos(\Delta/2)$ of the medium's own weight. It needs half a turn.
- *By head:* a closed line of flux goes in as often as it comes out.

The state here is the one of the boiling step (`boil/bo_medium.py`): the four-port net on a finer grain, strength one half, the gap the voxel's medium with time run backward, and a dial. The twist of each state is worked from the state itself, as the share of the four-sphere that its four-part arrow sweeps over all waves.

## 3. A slip

Take a line of voxels whose pattern repeats every $p$ voxels, with $r$ movable units to a repeat. It has $p$ equally good places to start. Where one part of the line has started one voxel later than the rest there is a *slip*. *Standard* (Su and Schrieffer 1981): the slip carries $r/p$ of a unit, up to whole units. *By head:* if every voxel holds a whole number of units, as an empty medium of alike voxels has to, the slip carries whole units only. Then the third has to be put into the background.

## 4. A corner

*Standard:* a cube of table salt, made of whole charges only, carries exactly an eighth of a unit at each corner (Watanabe and Po). A layer with a turn of a third can carry thirds at its corners (Benalcazar, Li and Hughes), and thirds and quarters have been measured in plates of small resonators (Peterson and others).

**The layer.** Cut the four-port net square to one port. A layer of voxels then hangs together by three ports of each voxel, in six-sided rings, and the fourth port points out of the layer, up and down in turn. The middle of each ring is a gap. Voxels sit at $(\mathbf a_1+\mathbf a_2)/3$ and $2(\mathbf a_1+\mathbf a_2)/3$ from each gap. All three kinds of place are middles of a turn of a third.
**The patch.** Each voxel has one movable unit of charge $-1$ and a fixed $+1$. Outside the patch the unit sits on its voxel. Inside, every unit has passed through the boundary, and each gap holds two. The patch's edges run along rows of gaps and take in the voxels a third of a row farther out, which leaves the edges without charge.
**The corner's charge** is the sum of all charges with a soft weight that is one at that corner and nought at the others, the weights adding up to one everywhere.
**With hopping:** one place on each voxel and two on each gap, up or down in level by one unit; hops from voxel to gap, voxel to voxel and gap to gap, drawn at random up to 0.3 and alike under a turn of a third only.
**The turn at a corner** is how far the edge's direction changes there: a third of a turn at a corner of 60 degrees, a sixth at 120 degrees, minus a sixth at 240 degrees. Once round is one whole turn.

**Sharp or shared.** An electron that is handed round three places is there a third of the time and is always found whole. That is an average. A sharp third is found each time. To tell them apart, take the spread that comes from changes costing less than half of the medium's own gap: only those show in a slow measurement.

## 5. A knot

**States of a knotted line.** Let a direction without head or tail, or a charge's sign, come back reversed when it is carried once round a line. *Standard* (Machon and Alexander; in knot theory, Fox's colorings): each piece of the line then has an angle, and where the line passes under itself the two under pieces are mirror images of each other in the piece above, $x+y=2z$ in whole turns. The angles that solve this at every crossing, up to a common one, are the states at rest. Their number is the knot's determinant.
**The shapes:** a plain ring; two linked rings; (2,3); the figure-eight; (2,5); the Borromean rings as three long rings in three square planes; the neutron's four, which are those three with a fourth ring that runs through the middle along the turn of a third and closes outside.
**What goes through an opening:** the crossings of the flat disk that a ring spans, counted with their sense and without. For (2,3) and (2,5) the opening in the middle.
**What a justified knot needs** (*mine*): something that keeps the line from passing through itself; something that keeps it from being cut and joined the other way; a width; and a reason for this knot and no other.

## 6. A line that is full

*Grant's* idea, as I read it: the flux fills the opening to its limit, so it runs as a straight bundle of one width, and that is why one loop threads another. In numbers: one fluxoid at a top field $B$ has the radius $\sqrt{\Phi/\pi B}$. Two full lines cannot share a place. The shortest ring round $k$ such lines is $2\pi$ radii longer than a band round them. *Standard:* the lengths of tight knots are known: 25.13 radii for two linked rings, 32.74 for (2,3), 47.20 for (2,5), 58.01 for the Borromean rings.
**Full ports.** With his "3 ports map to 1": three alike ports that carry one share or none, either way, and one odd port that carries three shares or none. What goes in comes out.

## 7. Why three

*Mine, by head.* Two things that were not chosen for it leave three. First, the number of alike quarks in a proton has to be **odd**, because each has half a unit of spin and so has the proton. Second, if they are alike because a turn of the medium takes one into the next, they come in the numbers that the turns of a **repeating medium in three dimensions** allow. Those turns are a half, a third, a quarter and a sixth, never a fifth or a seventh. *Alike places* are places that the medium's turns and mirrors take into one another. The 32 kinds of such turns are standard. *Even enough for light* means that no direction can have its own speed for long waves, which leaves the five cubic kinds.

**The count of the last step but one** (section 9DD), with $N$ copies in place of three: electron, up and down together, where the $N$ downs share $s$ whole units and each up has one unit more than a down. *Standard* (Bär and Wiese), for the balance that the one-handed weak push needs: up $\frac12(\frac1N+1)$, down $\frac12(\frac1N-1)$.

## 8. Against measurement

*Standard:* the neutron's answer to fast electrons over the proton's is 0.724 at a share of 0.195 of the momentum and 0.455 at 0.825 (MARATHON). Fast electrons and neutrinos agree on a mean square charge of $5/18$ "within published uncertainties, which are typically only a few %". Whole charges for quarks, handed round three colors, were a real proposal (Han and Nambu). In its full form fast electrons cannot tell it from thirds, and two real light waves on a quark can: it is disfavored there.

## 9. Expected by head before this note was fixed

- **Q700.** On a flat wall and for a weak state it is $\cos 60^\circ$. On the net the strength is one half at a grain finer than a voxel, and heavier copies add to the twist. How much, I do not know.
- **Q701, Q707, Q708, Q709 and Q710** I have done by hand. They could hardly fail, and Q709 is short work: the numbers of turns divide 48 or 24.
- **Q702.** The first half is known. The second follows from counting.
- **Q703.** For a triangle of point charges I have done it by hand: one whole unit short, shared by three corners. The other shapes, the bite and the hopping I have not.
- **Q704 and Q705.** Whether an edge holds waves inside the gap, and how far the corners drift, I do not know.
- **Q706.** The states of all but the last are published. For the neutron's four rings I do not know the answer.
- **Q711** is arithmetic on published numbers.

**So the risk lies in Q700, in the shapes and the hopping of Q703, in Q704 and Q705, and in the neutron's part of Q706.**

## 10. The lines, fixed before any is worked by script

- Q700: "the boundary cannot step by a third where an electron lives: where the twist steps by a third of a turn the lightest wave on the wall weighs 0.45 to 0.55 of the medium's own weight on a flat wall and 0.35 to 0.65 on the four-port net with 7 grains in a voxel radius; where the step is half a turn it weighs less than 0.1 of it in both"
- Q701: "a closed line of flux is left with nothing: for a plain ring, (2,3), (2,5), the Borromean rings and the neutron's four rings, each at twenty random places, sizes and ways of lying on the four-port net, the thirds pulled where the line crosses the boundary one way are given back where it crosses the other way, although single crossings carry a third each"
- Q702: "a slip: with r movable units to p voxels a slip by one voxel carries r/p of a unit up to whole units, to 1e-3, for p from 2 to 5 and every r below p, so halves, quarters and fifths as well as thirds; with one whole unit to every voxel and a pattern that repeats every three, twenty media drawn at random give whole units only, to 1e-3"
- Q703: "a corner: on a layer of the four-port net with whole units only, a patch whose units have passed to the other side of the boundary carries at each corner two thirds of a unit for each sixth of a turn that its edge makes there, up to whole units, to 1e-3, for a triangle, a rhombus, a trapezoid, a hexagon and a shape with a bite, for point charges and for five media with hopping drawn at random"
- Q704: "sharp and not shared: in those media nothing costs less than half of the medium's own gap, so a corner's third has no spread in a slow measurement, while one electron shared by the three corners of a triangle adds a third at each on the average with a squared spread of 2/9, to 5 per cent"
- Q705: "the three is the layer's turn: on a square layer the same patch has charged edges with one unit to a voxel and halves at its corners with two, a piece of a line has halves at its ends, and where one of the layer's three directions is made half as strong again the corners of the triangle no longer agree with a third to 0.01"
- Q706: "knots: the states at rest number 1 for a plain ring, 2 for two linked rings, 3 for (2,3), a third of a turn apart, 5 for the figure-eight and for (2,5), and 16 in quarters for the Borromean rings, and none of the neutron's are thirds; so of AVE-Core's shapes only the electron's (2,3) carries thirds"
- Q707: "openings: through each of the Borromean rings one other ring goes in and comes out again, net nought; the neutron's fourth ring goes once through each of the other three; a (2,3) goes three times through its own opening, all one way, and a (2,5) five times"
- Q708: "full lines: the shortest ring round one, two, three and four full lines is 12.57, 16.57, 18.57 and 20.57 line radii, so nothing stops at three; if weight goes as length, the Borromean rings weigh less than ten plain rings and a (2,5) less than two (2,3); and with full ports, three to one, a line of one share runs on for ever or ends only where three meet"
- Q709: "three: of all sets of alike places in the 32 kinds of repeating media in three dimensions the only odd numbers are one and three; an odd set of alike corners is three and lies flat round a turn of a third; and every kind that is even enough for light has that turn; in four dimensions five occurs"
- Q710: "the count asks for odd: with N copies of up and down, voxel and gap can be exactly alike in every knot of the field for N of 1, 3, 5 and 7 and not for 2, 4, 6 and 8, whatever whole number of units the copies share"
- Q711: "against measurement: three alike loops with a third each would leave the neutron without charged parts, against 0.46 to 0.72 of the proton's answer measured; and a whole charge handed round three places would show a mean square of 1/2 to a fast electron, against 5/18 to a few per cent"

**What each outcome would show.** Q700 failing: a boundary could step by a third and still hold an electron, and the corpus's angle comes back in. Q701 failing: I have misread Gauss's law. Q702's second half failing: an empty medium could carry thirds on a line. Q703 failing: corners do not carry thirds on this layer, and the way that looks best to me is closed. Q704 failing: the corner's third is only an average. Q705 failing: the turn of a third is not what fixes it. Q706 failing: the proton's or the neutron's shape can carry thirds after all, which would be the best news for AVE-Core's picture. Q707 failing: trapped flux could hold the Borromean rings. Q708 failing: a full line caps the count, as Grant's idea would have it. Q709 failing: another odd number is open and three is not forced. Q710 failing: the count of section 9DD says more about three than I think. Q711 failing: averages are not excluded.

**To be reported and not tested:** the charges of three corners with nought to three electrons on them, set beside the proton, the neutron and the four charges of the Delta; whether spin comes out right; what the loss of a neutron's electron looks like; what would hold a patch together.

**What it cannot show.** That a quark is a corner. What a patch weighs, or why it would be there. Where the strong force's eight kinds of push come from. Why the up has spin. What a voxel is.

## 11. Sources

From the corpus and the branch:

- `manuscript/ave-kb/vol2/particle-physics/ch02-baryon-sector/topological-fractionalization.md`:88: "The denominator VALUE $3$ is FED IN"
- `research/2026-06-23_witten-angular-momentum-charge_result.md`:122: "The denominator equals `N` for every `N`"
- `manuscript/vol_2_subatomic/chapters/02_baryon_sector.tex`:31: "no two individual loops are linked directly, but the three together form an inseparable resonant triad"
- `manuscript/ave-kb/vol2/particle-physics/ch02-baryon-sector/proton-identification.md`:44: "+1 integer topological twist trapped at Borromean cage center"
- `manuscript/ave-kb/vol2/particle-physics/ch02-baryon-sector/neutron-identification.md`:13: "topologically threaded through its central structural void"
- `_orchestration/docket-entries/2026-08-23-route1-minimum-flip-ruling.md`:9: "would the loop occupying 2 ports not be the"
- `_orchestration/docket-entries/2026-08-23-route1-minimum-flip-ruling.md`:74: "The N-minimum question returns to OPEN in that sharpened form."
- `research/2026-08-24_theta-route3-balanced-polyphase_result.md`:275: "N=3 is the unique N that is both"
- `research/2026-07-08_electron-pi1-spinhalf_result.md`:85: "knot's embedding in ambient space"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:2551: "His three to one is right."
- `research/2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-and-the-electrons-weight-is-the-small-difference-between-them-the-partner-nature-offers-is-the-up-and-down-quark-together-and-the-price-is-a-proton-that-may-decay_result.md`:42: "those that count even in every knot of field are the 16 whose three numbers are all even or all odd"

Published, looked up before this note was fixed:

- Swingle, Barkeshli, McGreevy, Senthil, 2010, a twist that is a fraction of half a turn is "only possible in a gapped time reversal invariant system" that also has loose fractional charges: <https://arxiv.org/abs/1005.1076>
- Maciejko, Qi, Karch, Zhang, 2010, the same built from an electron that is "a bound state of three fractionally charged" parts: <https://arxiv.org/abs/1004.3628>
- Su, Schrieffer, 1981, slips of a third and two thirds: <https://scilit.com/publications/004ecf4e0ffa35bec898c8b0297631d0>
- Watanabe, Po, 2021, an eighth at each corner of a salt cube, a quarter for a square and a half for a line: <https://arxiv.org/abs/2009.04845>
- Benalcazar, Li, Hughes, 2019, corners in thirds on a layer with a turn of a third: <https://arxiv.org/abs/1809.02142>
- Peterson, Li, Benalcazar, Hughes, Bahl, 2020, "finding 1/4 and 1/3 fractionalization": <https://arxiv.org/abs/2001.03629>
- Machon, Alexander, 2014, the number of states of a knotted line "is equal to the determinant of the link"; three for (2,3), sixteen in quarters for the Borromean rings: <https://arxiv.org/abs/1402.6898>
- Kleckner, Kauffman, Irvine, 2016, knots of vortex lines in a superfluid: "Without exception, we find that the knots untie efficiently and completely": <https://arxiv.org/abs/1507.07579>
- Ashton, Cantarella, Piatek, Rawdon, 2011, lengths of tight knots: <https://arxiv.org/abs/1002.1723>
- Bär, Wiese, 2001, "Can One See the Number of Colors?": <https://arxiv.org/abs/hep-ph/0105258>
- MARATHON, 2021, neutron over proton: <https://arxiv.org/abs/2104.05850>
- Kalantarians, Keppel, Christy, 2017, electrons against neutrinos: <https://arxiv.org/abs/1706.02002>
- Rindani, 2002, "How do we know the charges of quarks?", whole charges "strongly disfavoured" by light on quarks and not by fast electrons alone: <https://arxiv.org/abs/hep-ph/0210054>

*Standard, from memory:* Witten's effect (1979); Pati and Salam's lepton as a fourth color (1974); the 32 kinds of turns of a crystal.
