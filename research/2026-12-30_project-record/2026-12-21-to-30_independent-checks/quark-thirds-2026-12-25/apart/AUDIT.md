# Audit of Q754 to Q762 (half of an electron's charge on the point, half in the coat)

Order kept: test note, own work and `own_verdict.md`, then the saved scripts, then the result note, then section 9GG of the living document.
Own code: `own/`. Copies of the saved scripts and their fresh outputs: `rerun/apart/`. Nothing was written outside this folder.

## In one breath
All nine lines come out as written numerically, with one reservation (Q755). They are the standard theory's hypercharge/label split in other words, and the published figures were read correctly.
What does not hold are sentences that forget the RIGHT halves ("there are no thirds up close", "a voxel never meets a whole electron"), a list called complete after some states were left out unsaid,
and a contrast ("a whole unit would give 1") that is no rival anybody holds.

## What I ran
- ap_sum, ap_nets, ap_measured, ap_list, ap_price, ap_after, ap_check: all rerun in copies, seconds each. All seven .json files come out the same apart from run times.
  (My first try did not run anything, because the timing tool is missing here, and compared copies with themselves. I deleted the copied outputs and ran again. Only the second run counts.)
  One change in the copy: workers=4 to workers=1 in ap_nets.py. Picture and note generators not run. The nine frozen lines are word for word those of the test note.
- Own: q754.py (40 digits), q755.py and ring.py (net readings in space, two methods), q755b.py (in wave numbers), meters.py, uneven_direct.py, lep2.py, share.py, extra.py, thirds.py, rest.py.

## Sources opened
- LEP2 table 3.4 (arXiv 1302.3415): read twice, from two copies of the text, same numbers; every number in ap_count.py agrees. Read through a web reader, not from the PDF by eye.
- Neutrino on electron: arXiv 1303.5522 table 4 (-0.045 +- 0.016, -0.507 +- 0.015) agrees. The particle data review 2024 has -0.040 +- 0.015 and -0.507 +- 0.014. The 2026 review: could not open that part.
- 2005.03799 (0.693 +- 0.014), 2011.02301, hep-ph/0002172 (2.8e-19 m), 1607.00790 ("the cross sections become similar", above 10,000 GeV^2), 1508.07161 (159.5 +- 1.5 GeV): agree.
- 2110.15051, 1712.04721, the 2026 weights and the quotation from 2301.07226 (its abstract was opened, the quotation not looked for): not checked.

## Translation
Share = hypercharge Y. Label = T3. First net = B field, second = W3. Coat = Higgs doublet. A meter on the first net = a probe with Y only, such as a right-handed electron.
Own derivation: (photon + Z between e_R and f_L) = (B exchange with the tie, for a unit of pure Y) x [Y + T3 m_W^2/(q^2+m_W^2)]. Exact at tree level with cos = m_W/m_Z.
The bracket is the ratio of two amplitudes, e_R on f_L over e_R on e_R. So it does not hang on gauge or on the choice of fields.

## Is half more than a way of counting?
Yes in one sense. Up close a left electron pushes on a right one half as hard as another right one does: Y_L/Y_R = 1/2. That is an observable ratio. If I leave the share x on the left half's point free
(total -1, standard theory otherwise), the 14 LEP2 asymmetries give x = 0.498 +- 0.006.
No in another. That half of the charge LIES in a cloud of reach hbar/(m_W c) is a reading, and it changes with the yardstick:
| yardstick | on the point | around it | reach |
|---|---|---|---|
| over a unit of pure share (the note's) | 1/2 | 1/2 | 2.46e-18 m (W) |
| over a fixed strength, that of light far out | 0.644 | 0.356 | 2.16e-18 m (Z) |
| field of the first net really enclosed, share units | 0.500 | 0.277 | 2.16e-18 m (Z) |
| a meter that feels the label only | label 1/2 | share 1/2 | 4.58e-18 m |
| light and the Z apart (the books) | 1 | 0 | none |
The field of the first net is the gauge-invariant one, and it has poles at 0 and m_Z only. The gauge-invariant form of the half is: the bare left lepton has hypercharge -1/2, and the compound of it with the Higgs field
(Froehlich, Morchio, Strocchi) has -1 or 0, the Higgs field bringing -1/2 or +1/2. That supports the count of ends. It does not give a spread of charge in space.
A second invariant statement, already in the note: what really runs differs between left and right halves by exactly a half (-0.277 against +0.223).

## Line by line
- **Q754 holds.** 6e-41 at 101 momenta x 4. Algebra. Could not have failed.
- **Q755 holds only for one meaning of "a meter finds".** The one-per-cent test solves the second net alone, with the first net held at nought. No meter on the first net is read. With both nets live, a meter that compares
  its reading with that of a unit on the first net gives: by volts up to 0.36 off the law at every strength; by force 0.018 at sin^2 = 0.223, 0.059 at 0.5, 0.175 at 0.8 (reach 20). The tail runs over the shorter Z length
  (0.88, 0.71, 0.45 of the stated one). In wave numbers it is exact. "The whole of both far out" holds for the ratio (rerun: 0.99999 all round). For nature's strengths the drawn curve is right to 0.02 by force.
- **Q756 holds.** Mean 0.5612 +- 0.0092, count 0.5582, the standard theory's own table 0.5606. Ratio 0.380 +- 0.011. Needs no separated beams: the angle splits like from unlike. Assumes one push in the s-channel and light leptons.
  Could have failed, but LEP2 published the agreement in 2013.
- **Q757 holds.** 6.858 +- 0.085, count 6.82 (theirs 6.81), standard theory's table 6.78. The right halves of quarks enter this count with 2/3 and -1/3 on the point and make 26 per cent of the hadrons.
- **Q758 holds.** 0.517 +- 0.025. This is a measurement of the mixing: 0.499 with 0.2315, 0.484 with the low-energy 0.2386. Newer mean: 0.523 +- 0.023. Four solutions fit neutrino data alone; other data and one-Z exchange choose.
- **Q759 holds as frozen, for left halves.** See A3.
- **Q760 holds.** 273.13; 157,265; 1.195e43. No free particle with whole charge and whole spin is lighter than the pion (the lighter charged ones are electron and muon).
- **Q761 holds.** 0.6974 against 0.693 +- 0.014. Standard lowest-order formula. "Coat" for lengthwise W's is exact only at high energy.
- **Q762 holds.** Own run: 5.08e13 GeV, 43.22 + 43.22 + 25.74 = 112.17. The scale is defined by the matching, so the sum is an identity. The width assumes a right-hand W exactly as heavy as that scale.
Could have failed against data: Q756, Q757, Q758, Q761. All are known successes of the standard theory. The rest could not, apart from slips.

## Faults
- **A1 (high). "There are no thirds up close."** True of left halves only. Right halves of quarks have 2/3 and -1/3 on the point, as far as anyone has looked. The saved count itself uses that. If right quarks also showed only a sixth,
  hadrons would be 5.27 to one, 19 errors from 6.86.
- **A2 (medium). "A voxel never meets a whole electron. What crosses its contacts is an end with half a unit and a label."** Not so for the right half: whole -1, no label. Even in the four-strand picture its cloud, 3.9e-30 m,
  is 130 times narrower than the voxel spacing 5e-28 m. The living document says it rightly elsewhere (rows on "what is found up close", question 117).
- **A3 (medium). "Nothing too many, nothing missing"; "make just the quarks and leptons of one family".** The script skips pairs with a twist that go once round each other, while it keeps such pairs without a twist (they are the W and the Z).
  Kept, they give 16 more kinds, spin 1/2 and 3/2, none known. The skip is not reported. Right halves are not on the list either, nor is light.
- **A4 (medium). "A whole unit on a point would give 1", "whole thirds would give 3.79".** That is light alone, without the Z. Nobody holds it, and the section's own last bullet says the books have the whole unit on the point. They give the same 0.40 and 6.8.
  So "60 errors" and "36 errors" speak against leaving out the Z and not for the half-and-half words.
- **A5 (medium). "Found 0.40 +- 0.01 of a unit" as a measurement.** The script multiplies the count by the root of measured over predicted rate. The size of "a unit" comes from the standard theory, as do the radiation corrections.
  Right-on-left and left-on-right are not told apart. What is measured without that is 0.380 +- 0.011, unlike over like. My own way gives 0.402 +- 0.010, so the number is right as a consistency check.
- **A6 (medium). Q755 and "runs over the ties into the first one, over hbar/(m_W c)".** Tested on the second net alone. What really runs is 0.28 and not 0.5, over the Z's reach. The result note says the 0.28 in its section 5; the living section does not.
- **A7 (medium). "An electron without its twist is a W" and "both are two ends".** Holds for charge and label numbers. But only the lengthwise part of a W is coat, by the note's own 0.70. The crosswise parts are the label net's own wave and exist without a coat.
  Charge -1 without the twist also needs one unit of spin and motion round each other.
- **A8 (low).** The neutrino's 0.517 is given in the living section without saying that only point times reach squared is measured, at 0.1 GeV/c, and that the yardstick moves it from 0.48 to 0.54.
- **A9 (low).** Muons are left out of the squeezed electrons. They come in at 5.2e42 and raise the whole charge density at the pion's threshold to 1.5e43. A single electron cannot do the step; it needs something to take its momentum.
- **A10 (low).** "The left half pushes on itself 1.6 times as strongly" uses all three label fields. With the two nets of this step it is 0.71 times. Not said.

## Verified directly, and only inferred
Directly: the identity, the net readings, the two averages, the neutrino arithmetic, the list, weights, running strengths, and that the scripts give their saved outputs.
Only by the saved scripts: uneven nets (0.63 and 0.99999), spinor check of the count, least-energy pion check, second-order running (4.4e13), shell-by-shell check.
Inferred: that the web reader gave the tables rightly (two reads agree, and the values match the script's); that "nobody holds" light without the Z.
Not checked: IceCube paper, 2026 weights at source, commit hash, picture and note generators, correlations between LEP2 entries (published as under 10 per cent apart from the hadron rates).
