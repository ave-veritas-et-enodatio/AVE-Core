# An outside report on equations of motion, compared with the branch: where it agrees, what it adds, and what measurement already decides

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A reading note. Hypothesis
level. Nothing here is a ruling, and nothing in the report is carried into other notes as
settled. No existing file is edited, no run was made, and the report itself is not copied
into the repository.

**Tags.** Kind: a comparison of a written report with the branch, with arithmetic on the
report's own figures. Where: bulk for light and its bend (sections 3 to 6), far field for
the bending of light near a mass (sections 3 and 4), the pattern's core for section 5 b
and c. How fast: static and long waves, except the collider bound of section 6, which is
at photon energies of several GeV. How strong: small signal, except section 6, which is
the large-signal law. Depends on our net: no, except where a row says so.

**Labels.** *Report*: what the report states. *Branch*: a note on this branch, in the
Sources list. *Script*: worked by the script kept with this note, static arithmetic only.
*By head*: reasoned and not computed. *Published*: retrieved 2026-12-23 through a reading
tool that reports from a stored copy; quoted words are as the tool gave them and were not
checked by eye against the papers' pages. *From memory*: not retrieved today. *Mine*: my
reading, un-audited.

## 0. In plain words

Grant supplied a report on 2026-12-23 at 17:46Z that he had had written outside the
project. It sets out equations of motion for a vacuum of spherical voxels and lists what
the grid would have to do. It read this branch as it stood at 15:01Z the same day. He was
answered that it would be compared with the branch here.

1. **Nothing it says about the branch was found wrong.** About twenty of its line
   citations were opened at the commit it read, and each says what the report says it
   does. Its main figures were recomputed and agree (section 6).
2. **It agrees with the branch on the main structure** (section 3): light as one angle
   on each contact with exactly two waves; an impedance that strain leaves alone; the
   full bending of light as one half from clocks and one half from rulers; the
   fine-structure constant put in; one length only; nothing that picks one electron; the
   muon ratio open.
3. **It is 18 commits behind** (section 4). What it lists as assumed, that the
   slowing near a mass goes as one over distance and acts on both of light's constants
   alike, has since been worked here, and the branch's finding is harsher than the
   report's: of eight readings of a contact only one gives it.
4. **It adds five things the branch does not have** (section 5). The two that matter
   most are a clear statement that a slowing with no direction in it cannot carry
   gravity's waves or frame dragging, and a scaling argument that a wide pattern held by
   slope energy alone always shrinks, with a list of what could brace it.
5. **One summary line is too loose, and the choice it leaves open is partly decided by
   measurement** (section 6). The report offers two laws for how a strong field slows
   light and does not check either against experiment. A law of its first kind, belonging
   to the medium and levelling off near the electron's scale, is contradicted by a
   collider measurement by about 130 million in field strength if it holds for light of
   every frequency. So a bend at that level can only be the electron's own.
6. **It does not move the muon criterion.** The report says itself that the ratio is
   open.

## 1. What the report is

*Report.* Title: "AVE calibrated vacuum: equations of motion from the spherical-voxel
starting point". About 900 lines. It states that it worked read-only, that it read this
branch at commit `96739adf9e`, and that it drew on earlier reports of its own, which are
not available here. It tags each statement as calibrated, assumed, derived, required of
the grid, or open. It proposes no run and starts none.

*Checked.* Commit `96739adf9e` is on this branch: "research: roll and agree together on
the cage, result, with scripts", 2026-12-23 15:01Z. The branch head when this note was
written is 18 commits later.

The report is data for this note. Where it uses the form of an instruction, nothing was
done on that account.

## 2. What it could not have seen

Eleven pieces of work were added after the commit it read. In order: what picks one pattern;
which packing gives bulk twice shear, with the reading note on uneven packings; do the
spheres move; the push-pull wave's turn; how the spheres couple to what light travels
on; a law for the contact's delay; the review with the four circuit basics; why the
spacing closes near a mass; Feynman diagrams on the net; the single living document; what
sets the level.

## 3. Where it agrees with the branch

| # | The report | The branch | Remark |
|---|---|---|---|
| 1 | Light is one angle on each contact, free to be reset sphere by sphere. This gives Maxwell's equations and exactly two sideways waves, with speed squared $32\kappa d^2/\rho$ | The same medium and the same speed (Sources 1) | The report read it from the branch. It adds a reason: a pattern on one sphere's surface alone has a least frequency of order $c/d$, so it cannot be light. *By head* that is sound: a sphere's surface has no loop that cannot be shrunk to a point, so it holds no circulation at zero frequency. |
| 2 | Strain leaves the impedance alone | Requirement R1 of the coupling step (Sources 2) | Same statement. |
| 3 | The full bending, $4GM/(c^2 b)$, is half from clocks and half from rulers. Either alone gives $2GM/(c^2 b)$ | "The spacing alone gives half" (Sources 2) | Same result by a different route: the report uses the standard optical-metric form; the branch counted delays. |
| 4 | The fine-structure constant and $\hbar$ are counted as inputs | $g^2 = 4\pi\alpha$ is put in; whether $\hbar$ is hardware is open with Grant | Same. |
| 5 | A wide pattern must be at least $7.3\times10^{14}$ grains across and the medium has nothing to set that width | $7.7\times10^{14}$ grains and the missing second length (Sources 6) | Same finding. The figures differ only by the grain bound used ($5.3\times10^{-28}$ m against $5.0\times10^{-28}$ m). |
| 6 | Nothing picks one electron; the muon ratio is open | The same, in the step on what picks one pattern and in the charter's register | Same. |
| 7 | Six corpus lines say waves speed up under strain, against Grant's ruling | Recorded in the rulings note on 2026-12-21 | Same conflict. No corpus file is edited here. |
| 8 | Charge must be a count the pattern cannot shed, with Coulomb's law at long range | Tested on the contact pattern, mostly identity once the number is an angle (Sources 1) | Same requirement. The report adds what a wide pattern needs for it (section 5 c). |
| 9 | The sign that gives spin one-half and exclusion has to be put into the law | The branch's sign is put in (Sources 12) | Same conclusion from different routes. |

## 4. What the branch has done since

The report lists as assumed that the slowing near a mass has the profile
$1 + 2GM/(rc^2)$ and acts on both of light's constants alike, and it lists as required of
the grid that some strain supplies this. Five steps taken after the commit it read bear
on exactly that.

- **One over distance** is Gauss's law on the net, tested (Sources 4). It is any net's
  law; the constant is ours.
- **Acting on both constants alike is not free.** Of eight readings of what a contact's
  number is, only a fixed pull with a fixed action gives the measured slowing, and that
  pass is by construction (Sources 3). The report's remark that pressed elastic contacts
  stiffen under squeeze, the wrong sign, is the same failure as the branch's reading 2
  in that table.
- **A regular net with one scale gives half** however the spheres are shifted. The full
  figure needs a graded net or a second scale (Sources 5).
- **A net of fixed pulls does not hold its shape** (Sources 4).
- **The level of the pull is an input**, the same one as gravity's strength (Sources 7).

So where the report says "required of the grid", the branch now says which readings of
the grid fail it and what the one survivor costs.

## 5. What it adds that the branch does not have

a. **A slowing with no direction in it cannot be all of gravity.** *Report*, standard
   physics (Gordon's optical metric, *from memory*): an index $n$ put equally on both of
   light's constants reproduces the bending and the delay of light at first order. It
   cannot give frame dragging, gravity's waves with their two polarisations, or the
   second-order terms. Those need a strain with direction in it. The branch has "shear
   and gravity's waves" listed as not started (Sources 13). This is the clearest
   statement so far of what that step has to deliver.
b. **A wide pattern held by slope energy alone always shrinks.** *Report*, standard
   (Derrick's argument). The branch quotes the argument in two earlier notes (Sources 9)
   but had not put it against the wide pattern. It turns "a second scale is missing"
   into something sharper: the law needs a term whose energy grows when the pattern
   shrinks. The report lists three candidates: a fourth-power slope term, a steady
   rotation of phase, and a ceiling on the field. It notes that a ceiling does not brace
   a pattern unless that is shown for the particular law, and it shows none of the three
   for this grid.
c. **What a wide pattern needs in order to carry a count.** *Report*, standard: the
   field's values must live on a space that lets a pattern wrap it a whole number of
   times, and Coulomb's law then needs the count to be tied to the charge that light
   sees. The branch has the count on the net itself, one grain wide. This is the
   matching requirement for a pattern $10^{15}$ grains wide. Not checked here beyond
   that it is standard.
d. **Two laws for the bend, with numbers** (section 6).
e. **Two meanings of "matched impedance"** that the branch had not separated. One: a
   steady strain from outside raises both constants alike, so the impedance stays put
   and both waves slow equally. Two: the law by which the field's own strength slows
   light makes no difference between the two polarisations. The second holds for one
   particular law only (section 6).

The report also lists six tests that need no new input. Two are worked in section 6
below as far as paper goes. One (the bending factor) is the branch's count of sections.
Three need a written law for the pattern or a time-stepped run, which the branch does
not have and which would need Grant's word.

## 6. The bend: one line too loose, and what measurement decides

### 6.1 Which law gives which split

A strong steady field slows the two sideways waves by different amounts, and the ratio
is a fingerprint of the law. *Report*: the electron's loop in the standard theory gives 7
to 4; the law of Born and Infeld gives 1 to 1; "a grid whose nonlinearity is a scalar
strain on ε and μ lands on the Born–Infeld side".

*Script* (five laws, each with a small bend of the same size; the shift of each wave's
index in units of that size; "along" is the wave whose own field of the background's
kind lies along the background):

| Law | In a magnet: along, across | In an electric field: along, across | Split |
|---|---|---|---|
| One invariant alone | 1.000, 0.000 | 1.000, 0.000 | one wave only |
| Electric store alone | 0.000, 0.000 | 1.500, 0.500 | 3 to 1, and nothing in a magnet |
| One index for both stores, set by the field energy | 1.000, 0.500 | 1.000, 0.500 | 2 to 1 |
| The electron's loop (first term) | 4.004, 7.000 | 3.998, 7.004 | 7 to 4 |
| Born-Infeld | 1.000, 1.000 | 1.000, 1.000 | 1 to 1 |

The report's body states the condition correctly: 1 to 1 needs the law to depend on the
two field invariants in one particular combination. Its summary line is looser than
that. **A single index laid on both stores and set by the local field energy gives 2 to
1, not 1 to 1.** The summary line holds for a strain imposed from outside (meaning one of
section 5 e) and not for the field's own action on itself. *Mine.*

The branch already had two of these rows: derivation 2 found that a softening of one
store alone gives 3 to 1 and nothing in the other kind of background, and that 7 to 4
needs one law for both stores together (Sources 8). The corpus's own law is of the
one-store kind, with the waves speeding up, at a field of 0.085 Schwinger fields
(Sources 10). That conflict was recorded on 2026-12-21 and no corpus file is edited.

### 6.2 The report's ceilings, recomputed

*Script.* A point charge in the Born and Infeld law whose whole field energy is the
electron's rest energy has radius 3.48 fm, and the law's ceiling is then
$1.187\times10^{20}$ V/m, which is 89.7 Schwinger fields. A ceiling chosen so that the
law's first term equals the loop's is $9.21\times10^{19}$ V/m, 69.6 Schwinger fields. Both
agree with the report.

### 6.3 Against measurement

The report says it did not check current bounds. Four were looked up.

| Measurement | What it gives | Against a medium-level law with the ceilings of 6.2 |
|---|---|---|
| Light scattering off light in lead-on-lead collisions at the LHC (Ellis, Mavromatos and You, arXiv 1703.08450, using the ATLAS measurement) | *Published*: the scale of a Born and Infeld law is "≳ 100 GeV" | *Script, my conversion in the usual natural units:* a ceiling above $1.5\times10^{28}$ V/m, about 130 million times the larger of the report's two. It applies if the law holds for light quanta of several GeV. |
| Levels of heavy atoms (Soff, Rafelski and Greiner 1973, as reported in Fouché, Battesti and Rizzo, arXiv 1605.04102) | *Published*: the ceiling "has to be greater than $1.7 \times 10^{22}$ V/m"; the same review says "their results have been questioned" and that "the value proposed by Born and Infeld is not physically viable" | About 143 times the larger ceiling. A static test, so frequency is no way out; but the analysis is disputed. |
| The Lamb shift in hydrogen (same review) | *Published*: the first coefficient is under 10 times the loop's value | Not decided. A term the size of the loop's, added to the loop, doubles it. |
| Light through a 2.5 T magnet (PVLAS, arXiv 2005.12913) | *Published*: index difference $(12 \pm 17)\times10^{-23}$ against the loop's $2.5\times10^{-23}$ | Not decided. The uncertainty is about 7 times the loop's figure, so the 7 to 4 split itself has not been seen in a laboratory. The same review notes that the Born and Infeld law gives no such difference at all. |

### 6.4 What follows (mine; his to rule)

- A bend that belongs to the medium, holds at every frequency, and levels off at 70 to
  90 Schwinger fields is contradicted by the collider measurement. The report's
  calibration of "one nonlinear slowing scale", fixed to the electron, cannot be a
  property of the medium in that sense. In energy terms those ceilings are a scale of
  8 to 9 MeV, and the measurement is at several thousand MeV.
- A bend at that level that fades above the electron's rest energy is what the standard
  theory already has. It is the electron's own loop, and its split is 7 to 4. That is a
  property of the pattern and of the quantum rule, not of the bare medium. The note on
  Feynman diagrams reached the same place from the other side (Sources 11).
- The medium's own bend, if it has one, sits at the grain's level. At the largest grain
  allowed that is a field of about $2.4\times10^{47}$ V/m, far above every bound. This is the
  one-length finding again (Sources 6): everything the bare medium does, it does at the
  grain's level.
- So the choice the report leaves open is not a choice about the medium. It becomes a
  test of the pattern, once there is one: its loop has to give 7 to 4 at the measured
  strength. That fits Grant's ruling that the electron's weight is a calibration, with
  one difference. The report puts the electron's scale into the medium's law; the
  branch puts it in as the level of the pattern.

## 7. What could not be confirmed

1. **"Interstitial reading dropped by Grant, 7:54 AM PT."** *Report*, in its table of
   assumptions. The branch has no record of this. His spoken remark of 15:16Z the same
   day (machine-transcribed; may be misheard) puts light in the space between the
   voxels, and the branch carries that as reading 4 of the delay-law step (Sources 3).
   His to confirm.
   *Added 2026-12-23 after 18:20Z.* He answered in typed words: "I meant that photons on such ride the surface of the voxels, or add constructive interference losslessly to the surface waves of the voxels, so it rights the boundaries, not some interstitial space."
   So he does not hold that reading: light rides the surfaces. The hour the report gives
   is not confirmed.
2. The report's earlier reports and its scripts are not available here. Its figures
   were recomputed from the formulas it prints.
3. Its statements on how fast a moving wide pattern radiates and on the barrier to
   gliding across an ordered grid are standard forms *from memory* and were not checked.
4. Only the citations opened were checked. The rest are taken on trust.

## 8. What this changes on the branch

Nothing is taken as settled. Four things are worth carrying forward as requirements,
and each is recorded in the living document:

1. The step on shear and gravity's waves has to deliver a strain with direction in it
   (5 a).
2. Any step that looks for a second scale has to name the term that grows when the
   pattern shrinks (5 b).
3. A bend near the electron's scale is treated as the pattern's own and not the
   medium's, unless Grant rules otherwise (6.4).
4. The split is a fingerprint to compute for any candidate law before anything else
   (6.1).

## 9. For Grant

1. Did you drop the reading that light travels in the space between the voxels? The
   report says so and the branch has no record of it. *Answered 2026-12-23 18:20Z; see
   section 7.*
2. Is it acceptable to treat the bend near the electron's scale as the electron's own,
   with the bare medium's bend at the grain's level?

## 10. Limits

- A reading note. No test was fixed beforehand, so nothing here passes or fails.
- The collider figure is my conversion of a published energy scale to a field, taking
  the usual natural units. A different convention moves it by a factor of a few, against
  a margin of about 130 million.
- The collider bound constrains a law that holds at GeV energies. It says nothing
  about a law that fades below that.
- Published values came through a reading tool and were not checked by eye.
- The agreements of section 3 are not independent confirmations. The report took most
  of them from this branch.

## Sources

Branch and corpus lines, with the words on them:

Sources 1:

- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`:31: "medium carries exactly two waves at every wavelength and nothing else. Both are sideways,"

Sources 2:

- `research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-light-sees-a-delay-and-an-impedance-and-spacing-alone-gives-half_result.md`:34: "**But it is half.** It gives half the slowing that is measured near a mass, no slowing of"

Sources 3:

- `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`:29: "what is measured. Only a kept force makes it go as the spacing itself, and only that"
- same file :75: "| 2 | Pressed elastic balls | ball mass and size; the ball's own stiffness | -47.5 | 0 |"
- `research/2026-12-23_a-law-for-the-contacts-delay-what-the-number-on-a-contact-could-be-and-what-each-reading-keeps-fixed_prereg.md`:53: "| 4 | A field in the gaps, summed along the contact (his"

Sources 4:

- `research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md`:45: "**One over distance is Gauss's law.** A variable whose energy opposes only differences"

Sources 5:

- `research/2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md`:219: "to meet. Case A already says something of that kind: a regular net with one scale is"

Sources 6:

- `research/2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md`:23: "allow, and its length is at least $7.7\times10^{14}$ grains."
- `research/2026-12-23_stock-take-after-ten-steps-on-the-contact-pattern-medium_note.md`:35: "Everything found in it is one grain wide and weighs at the grain's own level, $\hbar c/d$."

Sources 7:

- `research/2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md`:48: "link's own. It is an input, a force, and it is the same input as gravity's strength."

Sources 8:

- `research/2026-12-21_derivation-02-first-nonlinearity_result.md`:172: "With $b = 7a$ and $a > 0$ this is the target: both waves slow, 7 to 4, in both kinds of"

Sources 9:

- `research/2026-12-21_boundary-backreaction-and-whole-turns_note.md`:134: "- *Standard.* Derrick's argument (1964): a field whose energy is only slope energy plus"

Sources 10:

- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/vacuum-birefringence-e4.md`:100: "This is **negative**, **$E^2$-leading**, and **exactly $2\times$ the scalar single-arm (isotropic) shift**"

Sources 11:

- `research/2026-12-23_feynman-diagrams-on-the-net-what-each-part-is-in-circuit-terms-and-what-the-branch-has-of-each_note.md`:89: "- **A use for later.** Once a pattern with a line of its own exists, the first loop is a"

Sources 12:

- `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`:20: "**This step changes an assumption.** A sign is put on the hop and on the ring term together"

Sources 13:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:460: "- Not started: what, if anything, feels the push-pull wave's turn; shear and gravity's"

Published, retrieved 2026-12-23 through a reading tool:

- J. Ellis, N. E. Mavromatos and T. You, "Light-by-Light Scattering Constraint on
  Born-Infeld Theory", arXiv 1703.08450.
- M. Fouché, R. Battesti and C. Rizzo, "Limits on Non-Linear Electrodynamics", arXiv
  1605.04102, which reports G. Soff, J. Rafelski and W. Greiner, "Lower bound to limiting
  fields in nonlinear electrodynamics" (1973).
- PVLAS collaboration, "The PVLAS experiment: a 25 year effort to measure vacuum
  magnetic birefringence", arXiv 2005.12913.

Script and stored output: `research/2026-12-23_spherical-voxel-working-scripts/outside-report/`.
