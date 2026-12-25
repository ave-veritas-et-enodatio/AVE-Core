# Does the vacuum sit where its phases meet? The published rule that gives 1/137, put on the four-port net. What counts as a hit, and does it hang on the net or on the number of ports? Definitions and tests

**Date:** 2026-12-25, 19:09Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Ten lines, Q1334 to Q1343. **None is worked by a script at this commit;** section 6 says what is known by head, from print or from the steps before. Paper only: energies of fixed nets and sums over them. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* light's lines, and the loads that hold them up. *Where:* bulk, alike at every port. *How fast:* the vacuum at rest; light is read slow. *How strong:* large signal, because the edge is where the lines' own noise is as large as a ring can take. *Depends on our net:* that is what is asked.
**Inputs, named as Grant's ruling asks.** **Planck's constant.** Also: the measured strengths, carried to the voxel's size by the known particles, and charge in whole units.
**Working assumption** (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one. *Against it, as an estimate:* the free line's even jitter. The tied line's energy keeps to it.
**Put in by hand, and by whom.** The rule itself, that the vacuum sits right at the edge between its phases (*published*, Bennett and Nielsen). Three sets of light's lines, one for each family (*published*, the same). A plain law for a ring. For lines of loads, what sections 9TA and 9TB put in.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*'s question behind this walk, 16:10Z: "No, we need to keep drilling in on the 68:1 ratio." The three steps before found that 68 can be a count, and that neither half of the nonlinear element picks it (sections 9TA to 9TC). One published rule does pick a number. I offered to try it on our net, and the project's
coordinator picked that at 18:52Z. It is not *Grant*'s choice, and *Grant* can redirect it. The coordinator's words: "Fix beforehand what would count as a hit, since 7 percent with a hand-put factor of three is easy to meet by accident." And: "say at the end whether the outcome depends on the net or only on how many ports or neighbors a voxel has", because *Grant* now leans to foam.

**The published rule** (D. L. Bennett and H. B. Nielsen, 1996, arXiv:hep-ph/9607278, read in full text). Light's lines on a net can be free, or tied up, so that charges cannot run apart. In between lies an edge. The rule says that the vacuum sits at the point where the most such phases meet, as ice, water and steam meet at one
temperature and one pressure. *What it puts in:* the usual cubic net, in space and time; three sets of every force's lines, one for each family; and links between the three sets of light-like lines. *What it gives:* one over the strength at Planck's length, for the part of the charge that is not the weak force's, 56 ± 5, where 55 is
measured. With the weak force's part added and carried down to slow light, 136.8 ± 9.

## 2. What I found while reading, before any test

- **The table behind the 56 ± 5 runs from 50 to 72** (*published*, their tables 6 and 7), by how partly tied phases are weighed. The best guess is marked by the authors.
- **They say themselves that a factor of about 6 is needed and that three sets without links give 3.** The factor comes as $N(N+1)/2$ with $N=3$, from three sets that are all linked with the same sign.
- **For one set on the cubic net the edge is measured well** (*published*). One over the strength, as slow light reads it there, is 5.4 (Vettorazzo and de Forcrand, 2003, arXiv:hep-lat/0311006: $e^2=2.31\pm0.01$). It is not the same for every law of a ring. Where partly tied phases come in it can be some 25 for the same unit of charge (*by head*, from their figure 18).
- **For the four-port net one set has been worked too** (*published*, S. D. Pace and others, 2021, arXiv:2009.04499), for lines that hold half a unit on every contact. There light's strength is 0 at one edge, 1/10 at another and 1/5 at a third, by which phase lies beyond.

## 3. Definitions

- **Lines tied, lines free.** Tied: to pull two opposite charges apart costs an energy that grows with the distance, and there is no light. Free: there is light, and charges can run apart. **Edge:** where the two have the same energy.
- **Plain line:** a line with a store and a spring of its own and no loads. Each contact costs $\frac U2n^2$ for $n$ field lines on it, each ring costs $K(1-\cos f)$ for the flux $f$ through it.
- **Smooth clock, clock in steps:** time as it is, or time cut into steps as long as light needs for one contact. The published cubic nets have both.
- **Strength by the count of small signals:** what $U$ and $K$ say for a slow weak wave that shakes nothing. On the four-port net, as on the cubic one, $1/\alpha=4\pi\sqrt{K/U}$ (*by head*). **Strength as slow light reads it:** with the line's own noise and pairs of loose poles taken in. It is the weaker line, so one over the strength is smaller.
- **Set:** one full set of light's lines on the net. **Linked sets:** a wave on one set also moves the others. **Share:** by how much one over the strength of the light that moves all sets alike exceeds that of one set.
- **A line of loads:** a line as in section 9TA, with nothing of its own but a small store. **Its edge** is taken where the flux through a ring jitters as much as on the plain line at its edge, on the same net and with the same clock.
- **One over light's strength at the voxel:** 104.4 at Planck's length to 113.2 for spacings of $3.5\times10^{-29}$ m, by known particles only (section 9TA). For the part of the charge that is not the weak force's, 55 to 71.
- **The nets.** Three ports (srs). Four ports (diamond). Six (cubic). Twelve (close-packed balls). **Foam by its faces:** the voxels fill space, each touches 14 others, and a line goes through a face (Kelvin's foam). **Foam by its seams:** the same foam, but the lines run along the seams, so four meet at every corner. The last has four ports like
  our net and is another net, and that tells net from ports. Contacts all alike, rings all alike; for the two foams also with the weights that their shapes give.

## 4. What counts as a hit. Fixed now

1. **What is read:** one over the strength as slow light reads it, with one line for one electron charge. The count of small signals is larger by about a factor of two. To choose between them afterwards would be a second dial.
2. **Allowed multiples, and why.** **1:** there is one light. **3:** a set for each known family, without links, the paper's first case. **6:** the same with all links, the paper's choice. **Nothing else is allowed,** and by name not the numbers of ports, rings, lanes or waves a side, because none of them is a set of lines.
3. **Hit:** the multiple 1, and within 10 per cent of 104.4 to 113.2, so from 94 to 124.
4. **A closer look and no more:** the multiple 3 or 6 within the same window, if my own error is below 15 per cent. The odds of meeting it by accident are then stated beside it.
5. **Miss:** everything else.
6. **A hit that the cubic net or the foam gives with the same multiple** is not the four-port net's.
7. **For a line of loads** a count is picked only if the edge gives one number and not a curve.
8. **The paper's own road,** through two parts of the charge, is not on trial for its match. That is known. I only ask what it says on the voxel's size.

**A trap that I know of beforehand.** Six sets with all links would give $6\cdot7/2=21$, and $21\times5.0$ to $5.4$ is 105 to 114, right in the window. Six waves at each port were a trial in this project. I know of no reason for six sets of lines, so this is no hit. In the list 1, 3, 6, 10, 15, 21, 28 there is a number near
almost anything.

**Net, ports or neither.** *The net,* if the two nets with four ports differ by more than 20 per cent in one over the strength at the edge. *The ports,* if these two agree to 20 per cent and the others move away from them step by step with the number of ports, by more than 20 per cent. *Neither,* if all nets agree to 20 per cent.

## 5. The lines, fixed before any is worked

My way to the edge:

- Q1334: "on the usual cubic net the energy of the tied line, summed over small groups of rings, and that of the free line, with its even jitter and the next order, cross within 10 per cent of the published edges: $\sqrt{K/U}=0.75\pm0.03$ with a smooth clock, 1.011 with a clock in steps"

The plain line, one set:

- Q1335: "on the four-port net the edge lies at $\sqrt{K/U}$ between 0.65 and 0.95 with a smooth clock, so one over the strength by the count of small signals is between 8 and 12"
- Q1336: "over the six nets one over the strength at the edge, by the count of small signals, stays within 20 per cent of the cubic net's, although the ports go from 3 to 14; so it is neither the net nor the ports"
- Q1337: "one set, three, and three with all links give 4.5 to 7, 13 to 21 and 27 to 45 on the four-port net as slow light reads it; none is a hit and none earns a closer look"

Several sets:

- Q1338: "the pattern in which the most phases meet does not give the factor 6 by itself: with three linked sets every whole number from 1 to 6 is open, by the signs of the links, and 6 is the top"
- Q1339: "with all signs alike the edge on the four-port net gives a share of 3 to 4 for two linked sets and of 6 to 8.5 for three"

The line of loads:

- Q1340: "its edge is a curve and not a count: when the store of its own goes from 0.3 to 10 per cent of the whole, the waves at the edge fall by a factor of 3 to 6, and 240 waves sit at the edge for a store between 0.2 and 2 per cent"

How much a hit would have been worth:

- Q1341: "if one over the strength at one set's edge were drawn evenly on a log scale between 3 and 30, one of the three multiples would bring light into the window in 8 to 16 per cent of the draws, and the paper's part of the charge into its own window, 10 per cent beyond 55 to 71, in 30 to 45"
- Q1342: "the paper's own table, 50 to 72, takes in every spacing from Planck's length to $3.5\times10^{-29}$ m, so its match says nothing on the voxel's size"

How far the vacuum is from that edge:

- Q1343: "at the edge free space would have 8,000 to 12,000 ohms as slow light reads it, where ours has 377, or some 465 at the voxel's size; and to tie up the lines of one voxel of our vacuum costs 3 to 10 times $\hbar c$ over the length of a contact"

## 6. What I know before any is worked

- **The plain rule must miss for light alone.** The edge of one set on the four-port net is published at a strength of 1/5 and 1/10, and 1/111 is needed. So Q1337 can hardly fail. What I do not know is how far the edge moves from net to net, what links do to it, and where the line of loads has it.
- **Why it might be neither the net nor the ports.** J. Cardy (1980) held that the strength at the edge is the same for all nets, as for a film of helium. That has been shown to fail for other laws of a ring (arXiv:hep-lat/0311006). For plain laws it is about right.
- *By head,* for the smooth clock: the jitter through a ring is $0.80\sqrt{U/K}$ on the cubic net and about 0.83 to 0.84 on the four-port net. With the crudest energies, $K^2/4U$ for each tied ring and the even jitter alone for the free line, the edge of the cubic net comes out at 0.84, which is 12 per cent high.
- *By head,* the $N(N+1)/2$: $N$ arrows of one length, each at 60 degrees to every other, add up to an arrow with $N(N+1)/2$ times the square of one. With angles of 60, 90 and 120 degrees mixed the sum of three can be 1, 2, 3, 4 and 5 as well.
- **For lines of loads the jitter at all beats is there from section 9TA** (`traffic/out/fast.json`). For the mark used there, 0.495, it takes 786 to 183 waves when the store goes from 0.3 to 10 per cent, or 586 to 139 with the tied part 1.39. So the curve in Q1340 is known in kind, and what is missing is the right mark for four ports and a smooth clock.
  I expect about twice the old one.
- *Arithmetic:* 377 times 137 over 5.4 is 9,500 ohms. Over 111 it is 465.
- **Not asked here:** whether anything holds a vacuum at such an edge. Section 9KC found that a balance holds a level steady, and at a value of its own. Here $U$ and $K$ are hardware, and nothing I know of exchanges them.

**Energy.** By the rule that *Grant* agreed to at 17:23Z the result has to say what goes in, what is stored and what goes out, and what pays for any gap.
