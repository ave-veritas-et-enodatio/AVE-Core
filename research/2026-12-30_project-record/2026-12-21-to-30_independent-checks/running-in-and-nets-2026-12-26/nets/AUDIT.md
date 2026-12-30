# Check of "nets": Q970, Q971, Q972, and Q979, Q980

Order kept: test note only -> own scripts and own_verdict.md -> saved scripts and outputs -> result note -> section 9DT.
Own scripts are in own/. Copies of the saved scripts and their reruns are in rerun/ (nl_groups, nl_five, nl_forward came out letter for letter the same; nl_reflect the same light and spin lines).

## Answer to the main question
**Demands.** (1) Some symmetry of the net takes any wire to any other. (2) Every cell has its own last and its own next beat as wires, along one common time direction. (3) The net hangs together and does not pile up cells without end. (4) The mirror square to a wire is a symmetry. (5) Light has one free number.
**Then only 8, 20 and 24 neighbors are left. This can be proved, and the note does not prove it; it only looked at nearest wires on six plain lattices.**
- From 1 and 2: carry the time direction over by the symmetry that turns the own wire into some other wire e. Every cell then has wires to +e and -e. So every cell has the same set of wires, and the net is the plain lattice these wires span. Out: diamond and all nets with unlike cells, the 16-neighbor edge net of the 24-cell honeycomb (each of its three kinds of cell lacks 8 of the 24 directions), and patterns that never repeat.
- From 4: the set of wires is closed under its own mirrors, all wires are equally long, all lie in a lattice. That is a root system with roots of one length and equal parts, of full rank four: 8 (four right angles), 12 (two planes), 20, 24. Nothing else, on any shell.
- From 5: 12 is out.
- Brute force over 124 shells of the six lattices: own mirror only with 8, 12, 20, 24 wires.
**Is the mirror needed, or only enough?**
- Plain wave with equal wires: needed. If energies are real for all slow waves, the surface of levels maps onto itself under the mirror, and so do the wires (argument uses that the surface is in one piece near nought). Numbers: every star without that mirror has complex energies. Largest growth, in (kb)^3: 10 ports 0.027, 16 wires 0.024, 64 wires 0.014, 32 wires 0.013, 18 wires 0.012; 96 wires on the 24-lattice 7e-5 (kb)^5.
- Enough: for plain waves, and for light on equal smallest loops, yes; all levels found real on 8, 20, 24.
- For an electron's halves: not enough. See F1.

## What was run and found
- Groups: 384, 1152, 240, 240, 288, 144; nearest wires 8, 24, 20, 10, 12, 18; plain wave 1 on all, half 1 on all, light 1,1,1,1,2,2; first uneven power 4,6,4,4,4,4.
- A gravity-like wave (table of ten, h h p p) has 9 free numbers on 8, 5 on 24, 11 on 20, against 4 for a round law. Symmetry of the net alone does not give it one pace. The note reaches one number only by the further demand that names cost nothing (Q976).
- E/k - 1 for slow waves: 8 wires: plain and light -(1/18 to 1/12)(kb)^2, half -(2/9 to 1/3)(kb)^2. 20 wires: plain and light +-0.022 (kb)^2, half +-0.087 (kb)^2; some directions run FASTER than the common speed. 24 wires: plain to -0.0012, light to -0.0005, half to -0.0074, times (kb)^4.
- Q972: 0.026896 (kb)^3 at small k, 0.02715 at kb = 0.3. It is the largest over directions; the mean size over the sky is 0.011. It comes from the FOURTH power term, p^2 = (1/15) sum (p.e)^4. New: light on that net's six-cornered loops, and light on the ten-wire net, grow at the same rate. So the note may use the plain formula for a gamma ray, though it does not say why.
- Time direction: growth is zero only for the ten directions port minus port; otherwise the largest coefficient is 0.008 to 0.055.
- Size: amplitude grows by e^(0.0269 k^3 b^2 d). 1 GeV over 10 billion light years: 4.1e14 at 3.5e-29 m, 86 at a Planck length. Over 1 Gpc one e-fold at 20 keV and at 0.33 GeV. Visible light: 6e-12, nothing to see.
- Foam that only reflects: 1/2, 1/3, 0.577 to every digit in first order if nothing else stands still. With what does not fit sent back at sign -1: 0.39 and 0.61 for light (found before reading that the note says so too).
- Q980: own formulas give 0.0754, 0.0384, 0.0132 and -0.0183, 0.1570, -0.0263.

## Faults
**F1 (medium). "There one top speed comes out with nothing set."** True for plain waves and light, slow. For an electron's halves it depends on the wire law, which is not said. With the bare law (direction times half on each wire) the 24-net has 72 weightless kinds instead of 16, and 44 of them have top speeds that differ by direction by 2:1 or 3:1; the 20-net has even whole surfaces of them, and isolated ones at 5:1. On both nets half of all levels at random wave numbers have complex energies. In print for the body-centered net in four directions, abstract only read (Celmaster and Krausz, osti.gov/biblio/5691811: some spurious excitations do not propagate as particles, and the continuum theory is not Lorentz invariant). With wires that mix the two halves (Wilson's, which the note's own Q980 script uses) all levels are real, but then weight nought is itself a setting (standard).
**F2 (medium). No size and no "slow waves" at the headline and the table.** The note's input size is 3.5e-29 m. There kb of a 3e20 eV ray is 0.053, and halves and light part by about 5e-4 (8 and 20 wires) or 5e-8 (24). Published bounds are near 1e-21. The living document, section 9PD and question 211, says 3.5e-29 m is out for 8 and for 24. The result note gives the bound for 24 only, does not say that its own input size breaks it, and says that the other two "pay the first debt" without any size. They need voxels of roughly a Planck length or less (section 9PD: under 2e-36 to 1.4e-35 m for 8 wires if the ray was iron; 20 wires was never worked, but parts at the same power).
**F3 (medium). "Three nets can not tell", and "if a voxel could not tell, everything would have one top speed".** The net with 12 neighbors also can not tell: by the note's own table any wire can become any other and the mirror is there. Yet light has two speeds on it. So by the rule as section 2 words it four nets pass, and the rule does not by itself give one top speed. The test note had put "one number for light" into the meaning of "can not tell"; the result note does not say so. The sentence "in standard words ... only on Z4, A4 and D4" is wrong for the same reason (A2+A2 has both).
**F4 (medium). Q979's fixed accuracy, 1 part in 10^4, is missed for light and this is not said.** At k = 0.0001 light came out at 0.4985 to 0.5001, up to 3 parts in 1,000 off, for a way of turning back that is counted as "holds". nl_verdicts.py tests with 4 parts in 1,000. In the limit of slower waves the shares are exact.
**F5 (low). The table's "power 3" for our four ports is wrong.** With both kinds of places taken together, the law is even in the wave number and the first uneven power is 4, as for the ten-wire net. The cube in (kb)^3 is the growth and not the power that tells directions apart.
**F6 (low). "In general s/(s+1) for a wave of spin s."** Computed only for lines alike in all directions. On cube lines spin 3/2 gives 0.577 to 0.667 and spin 2 gives 0.577 to 0.816 by direction. Holds on every foam for spin 1/2 and 1 only. A plain wave (spin 0) is no case of it.
**F7 (low). Completeness is not flagged.** The text does not say that only nearest wires on plain lattices were looked at. The list is right all the same.
**F8 (low). Q980's halves are those of one electron law (Wilson's with full mixing), not named in the text.** With the bare law the nearest tie is nought and the first one is two steps along.

## Could each line have failed?
Q970, Q971: no, known mathematics (Dade; degrees of the reflection groups). Q972: no, closed formula worked by hand first. Q979: yes in its last words, and it did. Q980: hardly.

## Verified directly / only inferred / not checked
Direct: all numbers above. Inferred: that the mirror is needed (short argument plus numbers on six stars, not a written-out proof); the size asked by cosmic rays on 8 and 20 wires (scaled from a published bound, not a shower calculation).
Not checked: the figures 5.4e-30 m, 1.3e-32 m and 1.96 beats of section 9PD; Q973 to Q978, Q981, Q982; that exactly six of Dade's nine groups are in one piece was not seen on the page cited (the nine are there), only taken as known.
