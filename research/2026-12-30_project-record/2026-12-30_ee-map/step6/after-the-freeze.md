# Step 6: everything that came after the freeze
The list and the lines were frozen at 21:26:01Z (frozen-list.sha256). Nothing in frozen-list.md has changed since. Times are UTC, 2026-12-30.

1. split.py and bets.py, 21:31 to 21:32Z. split.py first stopped because mpmath wasn't installed. No number of either was changed after its first full run.
2. The list says "candidates" and doesn't count them. There are 16 entries and A4 is C1, so 15 different ones.
3. pick-table.md, 21:41Z: two pass, A1 and C2. EXPECTED: A1 alone. WRONG. By "the one that gets read first wins" C2 is the headline: Mu2e prints late 2027 for its first run, and I found no printed date for A1.
4. loss_pays.py, 21:39Z, for opposite (a). The list only asked what circuit rules say about A1's sign. I added the sum over the loss (Kramers and Kronig) for each direction of light alone, because it says who pays for the delay. It comes to 1.0000 for both.
5. Two of the four rules in it can be dropped. Without "light of endless rate runs at c in the magnet too" a stuff can slow light and swallow none (Born and Infeld's law). Without "nothing is swallowed when there's no magnet" a magnet can speed light up. So "a magnet can only slow light, in every material on the project's map" (section 7) is too strong. It holds under the four rules.
6. EXPECTED: B3 gets the sharpest test of the rules. WRONG. B4 does: a wrong rule slips through in 4 of 100 cases, B3 in 36.
7. EXPECTED and came: no number is ours. B1 is read last. B2 and B5 can't both be true.
8. B5 can't be sunk by the sky maps as planned: its sum is 2.0 planned uncertainties above the least sum any rule can have. It falls if B3 falls, because all its tables obey the root of 2.
9. B2 can't be told from "the lightest one weighs nothing" by any planned meter (0.02 of a planned uncertainty apart). No planned meter reads a lightest weight of 0.0004 eV (opposite d).
10. The luck line can't be used for B2 and B5, because nobody has a reading of the sum, only limits. For C2 neither.
11. fourth.py: a real fourth neutral line (three of step 5's nine misses) would leave C2 at about 4e-51.
12. The number for C2 on the board: bets.py has 3e-55 for the sister process with a flash of light instead of a nucleus. In print: about 1e-54 (2612.04125). The page says "nought".

## Looked up on 2026-12-30, all titles seen
Split: 2005.12913 (PVLAS), 2610.39867 and 2611.04531 (x-ray laser), 2510.14064 (DESY's magnets), hep-th/0406216 (levels), hep-th/0605130 (loss and delay), hep-th/0602178 (signs), 1703.08450 (light on light). Muons: 2612.04125 (Mu2e), COMET's talk at indico.cern.ch/event/1522800. Neutrinos: 2609.37895 and 2204.13249 (JUNO), 2607.27410 and 2412.04959 (sky), 2601.18781 (Alikhanov), 2610.28143 (Saad). Tau: 2603.26879 and 2303.15790 (China), 2505.00272 (FCC-ee), 2406.03975 and 2604.19665 (its magnet). Higgs: 2504.00672 (pull on itself), 2604.24152 and 2208.00265 (electron's pull). Electron's magnet: 2507.11268. Muon with antimuon: 1904.08458, 1712.03429, 2605.16557.

## Before the page went up (21:55Z), added or changed since item 12
13. unseen_atom.py: the atom of a muon and an antimuon, scaled from positronium by the ratio of the weights. Split 42.055 THz, in print 42.329 (1712.03429). Even twin 0.605 ps. Odd twin 687 ps if no new door opened, really 1.8 ps (1904.08458), because the door to an electron and its mirror is open. It's A8 of the list, which fell on line 5.
14. A3's reading today is -0.71 to 6.1 (ATLAS and CMS together, 2602.23991, 95 %), not -1.2 to 7.2, for which I found no source. pick-table.md is changed.
15. The list says of the rules in B "none has a reason yet". TOO STRONG for B1: Sumino has a model in print that gives the ring for the electron, the muon and the tau (0812.2103), with new forces between the families. The page says "no agreed reason". B1 still falls on line 1.
16. The x-ray laser reads the split's square, so not its sign. Flipped over unflipped flashes tell the charges apart instead: 0.0744 for the electron (0.0748 with the next load), 0.5625 for a charge without the half unit, 0 for Born and Infeld.
17. B5's 88 to 89 meV lies over the sky's limit if dark energy is steady (59.2 meV at 95 %, 2607.27410), under it if dark energy may change (166). B2's 59.05 sits right at the first one.
18. A7: pairs of W out of light come at 1.34 +- 0.24 of the scaled sum (2010.04019, ratio worked out by the audit thread, redone by me: 3.13 +- 0.42 over 2.34 +- 0.27).
page-as-drafted.md is the text before items 15 to 18.
19. After the page went up, 21:59Z: B5 is six of Saad's twelve tables. In the other six the lightest neutrino weighs nothing, so their sum is the least one. The page had left the second six out.
20. SLIP OF MINE, found by the thread "Document the key vacuum framings" (22:13Z), redone by me: "2.3 and 9.6 times heavier stages" took gold and aluminum as alike. Aluminum turns muons less easily than gold: 0.68 to 0.85 of it if a flash carries the turn, 0.25 to 0.44 if the Z does (overlaps and capture rates of hep-ph/0203110, tables 1, 2 and 8). So Mu2e's first month reaches stages 1.6 to 2.2 times as heavy as gold's limit does, its full run 6.8 to 9.2 times. The line in out_bets.txt still says 2.3, 9.6 and 5.1, for nuclei all alike.
21. From the same thread, redone by hand: gold's limit already means stages of 320 TeV or more, if both rows hang on the bias at full strength and the Z carries the turn (the Z's own tie between electron and muon under 1.5e-7, half the product of two mixings). If only a flash carries it, MEG II's 1.5e-13 (2504.15711) already means under 4e-16 at aluminum, so Mu2e's first month would say nothing new there, its full run would. Sums: ../../key-framings/could-be-measured/muon_to_electron.py
22. Wording on the page: the x-ray laser counts the flashes that a second beam scatters; "keep" and "flip" are about those.
