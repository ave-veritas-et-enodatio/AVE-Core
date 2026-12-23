# Spherical-voxel program — CHARTER (success criterion and the terms it will be judged on)

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Class:** charter. It records a success criterion and proposes the terms for judging it, before
any model or calculation exists · **Lane:** paper only. No driver, no engine run, no KB or
manuscript edit, no claim minted, no status changed · **Status:** DRAFT. The criterion in §0 is
Grant's. Every term in §2 is a proposal that needs his confirmation. None of them is a ruling.

**Status update, 2026-12-21 (later the same day).** Grant accepted T4 (freeze first), T5 (the
0.23% and 1% limits) and T6.2 (the same model gives the tau), in his words: *"Yes, but let's
evaluate each time we use the limits"*. The limits are therefore defaults that are examined
again, with reasons written down, each time they are applied. All other terms in §2 remain
proposals. Record: `research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md` §1.1.

**What this is.** The top-of-effort statement for the work on this branch: what would count as
success, what may be used to get there, and what would count as not getting there. It is written
first so that the result cannot shape the test.

**What this is NOT.** Not a model. Not a prereg (a frozen prereg is written per attempt, §2 T4).
Not a claim that the criterion can be met. Not an edit to any existing file.

**Labels used.** *Grant*: his words. *Measured*: an outside measurement, source in §6. *Corpus*: a
quote with path and line, read at `73e324b5ab`. *Mine*: arithmetic or argument made here,
un-audited. *Proposal*: a term offered for Grant to accept, change or reject.

---

## 0. The criterion, in Grant's words

Spoken by Grant on 2026-12-21 and taken down by speech recognition, so the wording may be off by
a word. His typed confirmation of the wording is asked for in §5.

> "If we can prove the muon mass ratio from a model where we treat vacuum voxels as spheres and we
> do it on this branch, we will treat that as a success criteria for this program."

Two further statements of his from the same day set the frame.

On inputs, when asked whether the ratio must come out with no fitted parameter:

> "Correct, no fitted, but what about characterized? This is where we get into the form versus
> value. We need the bare minimum set of characterizations that the vacuum is a material. There's
> no material we have that was made that perfectly subsumes its intrinsic characteristics. You
> always have to characterize why would the vacuum of space be any different if it was a
> material."

On how the branch's notes are to be written:

> "Make sure the framing is there, it's academically honest, scientifically rigorous, and based
> on hard fundamental principles of proper electrical and mechanical engineering."

## 1. Plain reading

- **The number.** The muon's mass divided by the electron's mass. Measured: 206.768 2827(46).
- **The model class.** The vacuum is made of sphere-like cells ("voxels"). The muon and the
  electron are states of that medium.
- **The standard of proof.** "Prove", not "match". A formula that lands near the number is not
  enough (§3 shows such formulas have existed since 1952).
- **The inputs.** Not fitted. Characterized constants of the vacuum as a material are allowed,
  and the set of them is to be the bare minimum. The audit of that set is the companion note
  `research/2026-12-21_calibration-inputs-minimality-audit_note.md`.
- **Where.** On this branch.

## 2. Proposed terms (each one needs Grant's yes, or his own wording)

**T1. Target (proposal).** $m_\mu/m_e = 206.768\,2827(46)$, CODATA 2022 (measured). The
measurement is good to 2.2 parts in $10^8$, so the model's own error, not the experiment's, sets
the tolerance.

**T2. Allowed inputs (proposal).**

1. The characterized set: $m_e$, $\alpha$, $G$, with $\hbar$ and $c$. In a ratio of two masses
   $m_e$ cancels, so the ratio can depend only on pure numbers: $\alpha$, the gravitational
   number $\alpha_G = Gm_e^2/\hbar c = 1.75\times10^{-45}$, and numbers that come from geometry
   (mine; dimensional analysis, worked in the audit note §5).
2. Pure numbers that follow from the stated geometry of the spheres: coordination numbers,
   packing fractions, contact angles, winding numbers.
3. Structural choices (which packing, which contact rule, which degrees of freedom each sphere
   has, which state is called the muon), provided each is written down before the calculation
   and the alternatives are listed (T4).

**T3. Forbidden inputs (proposal).**

1. The muon mass, in any form. Corpus already holds this line in code:
   - `src/ave/core/constants.py`:127: "probe mass, NOT a substrate calibration input (the three imported inputs remain"
2. Anything measured from the muon or the tau: lifetime, magnetic anomaly, the Fermi constant
   (it is extracted from the muon lifetime), muonic-atom spectra, the tau mass.
3. Any other measured mass (proton, neutron, W, Z).
4. Any continuous number of the sphere model that is neither derived from the characterized set
   nor fixed by an independent measurement that does not involve the muon or tau. Examples: a
   grain-to-electron size ratio, a pre-compression, a ratio of contact stiffnesses. If the model
   needs one of these and cannot derive it, it is a fitted parameter, and the attempt does not
   meet the criterion. If Grant rules that such a number is a legitimate new characterization,
   it joins the characterized set for every later use, and the audit note's count goes up by
   one.

**T4. Order of work (proposal). This is the guard against numerology.**

1. Each attempt gets its own frozen note on this branch, committed BEFORE the number is
   computed. It states the model, every posit, every structural choice with the alternatives
   that were available, the derivation, and the model's own error estimate (T5).
2. Only then is the number computed, by a script that takes the characterized inputs and nothing
   else.
3. The result is logged in the attempt register (§4) whatever it is. Attempts are never deleted.

Why this matters (mine). Short expressions built from $\alpha$, $\pi$, small integers and roots
are dense near any target. §3 lists four that land within 0.6% with no accepted mechanism, and a
fifth that turned up by accident while this note was being written. With a window of
$\pm0.23\%$ and no prior idea where a lepton mass ratio should fall between 20 and 2000, one
blind attempt lands inside by chance about once in a thousand ($2\times0.0023/\ln 100$). Fifty
unrecorded tries make a chance hit a 5% event. The register is what keeps the count honest.

**T5. Tolerance (proposal).** The frozen note states the model's own truncation error $\delta$
before the number is computed. Then:

| Outcome | Condition | Window for $m_\mu/m_e$ |
|---|---|---|
| **Met** | within $\delta$ of the measured value, and $\delta \le 0.23\%$ | 206.29 to 207.24 at the widest |
| **Not met** | more than 1% from the measured value | below 204.70 or above 208.84 |
| **Open** | anything between | the model computes its next correction and is re-frozen as a new attempt |

Why 0.23% (mine). In measured physics the electromagnetic self-interaction corrects lepton
properties at relative order $\alpha/\pi = 0.232\%$; the electron's magnetic moment differs from
2 by $\alpha/2\pi = 0.116\%$ (measured, §6). A model worked to leading order in $\alpha$ cannot
honestly claim better than that until it computes the correction. Why 1%: the corpus's present
closed form sits at $+1.24\%$ (§3), so anything worse is not progress.

**T6. The same frozen model must also (proposal):**

1. Give the electron as its lowest charged state, and say what makes it the lowest.
2. Say what it predicts for a third state. Measured $m_\tau/m_e \approx 3477.23$ (value from
   memory, not retrieved today; to be retrieved before any freeze). Proposal: a model that gets
   the muon and is wrong about the tau by more than the same tolerance has not met the criterion.
3. Predict no further charged lepton below the measured exclusion, 100.8 GeV (measured), which is
   a mass ratio of 197,261, or give a reason such a state could not have been produced.
4. Give the muon the same charge as the electron exactly, and the same spin.
5. Not contradict the tests already banked on this branch: no vacuum grain at $\ell_{node}$ for
   matter in motion, and any grain it uses is below $6\times10^{-18}$ m
   (`research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md`).
6. Not make the muon stable, and not let it decay quickly into an electron and a photon. Measured:
   the muon lives 2.197 microseconds and the photon decay has never been seen (branching limits
   from memory, to be retrieved before any freeze).

**T7. "From a model where we treat vacuum voxels as spheres" (proposal).** The ratio must
actually depend on the sphere properties. A derivation that would go through unchanged in a
continuum with no spheres in it does not meet this clause, even if the number is right. The
frozen note says which sphere property the result depends on and what the ratio would be if that
property were different.

**T8. "Prove" (proposal).** A derivation in which every step is a theorem of the stated model or
a posit listed in advance; a script that reproduces the number from the characterized inputs
alone; and a review by someone other than the author that finds no fitted step. A simulation may
support a derivation but does not replace one, and any simulation needs Grant's GO first.

**T9. When is the criterion declared not met? (open; needs Grant).** One failed model does not
fail the program. A program that may try forever cannot fail at all, which makes the criterion
empty. Proposal: Grant sets either a number of frozen attempts or a date, after which "not met"
is recorded here.

## 3. Where things stand: known closed forms for the ratio

All values are my arithmetic from CODATA 2022 $\alpha$ and $G$. "Mechanism" means a derivation
accepted outside the paper that proposed the form.

| Form | Value | Off by | Source and status |
|---|---|---|---|
| $1/(\alpha\sqrt{3/7})$ | 209.326 | $+1.237\%$ | Corpus (below). Tier: closed-form match, no solver; one factor carries an open flag |
| $3/(2\alpha)$ | 205.554 | $-0.587\%$ | Attributed to Nambu 1952 (paper located, content not read today). Empirical |
| $1 + 3/(2\alpha)$ | 206.554 | $-0.104\%$ | Barut 1979 (retrieved). Model-based, not accepted as a derivation |
| $3^{1/4}(4\pi)^2$ | 207.826 | $+0.512\%$ | Empirical form in hep-ph/0608150 (retrieved) |
| Koide relation, given the measured tau mass | 206.754 | $-0.007\%$ | Koide 1982 (from memory). Empirical; uses the tau mass, so it is not a prediction from the characterized set |
| $2\ln(1/\alpha_G)$ | 206.111 | $-0.318\%$ | **Mine, and offered as a warning, not as physics.** No mechanism. It appeared the first time a logarithm of $\alpha_G$ was taken for the audit note |

The last row is the point of the table. A form with no physical content landed within a third
of a percent on the first try. Closeness alone proves nothing at this level. What would carry
weight is a mechanism fixed in advance.

Corpus position, quoted:

- `manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/lepton-spectrum.md`:45: "\approx 107.0 \text{ MeV} \quad (\text{Exp: } 105.66 \text{ MeV, } +1.24\%)"
- `manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/lepton-spectrum.md`:84: "matched closed-form CONSISTENCY — NO solver." / "the muon factor \"is asserted\" and the tau factor is \"identified rather than derived\""
- `manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/lepton-spectrum.md`:29: "Grant's physics adjudication pending."
- `manuscript/ave-kb/vol2/particle-physics/ch06-electroweak-higgs/lepton-spectrum.md`:17: "The nodes themselves remain fixed at $l_{node}$ spacing (Axiom 1)."

The last quote matters for this branch. The corpus muon is a pattern on nodes fixed at
$\ell_{node}$ spacing. The 2026-12-21 ruling took $\ell_{node}$ away from the vacuum's grain
(site map, `research/2026-12-21_voxel-pitch-ruling-site-map_note.md`). So the corpus form above
is not a candidate for this criterion as it stands: its stated footing is the thing the ruling
removed. The corpus tau form, $8\pi/\alpha = 3444.09$, is $-0.953\%$ from the measured ratio.

## 4. Attempt register

| # | Frozen note (commit) | Model in one line | Stated $\delta$ | Result | Outcome |
|---|---|---|---|---|---|
| 1 | `research/2026-12-22_what-law-gives-the-big-ratio_prereg.md` (`afd7796`), test K3g | Arithmetic family, not a model: the slip of a ring taken alone, on the net's two shortest closed loops (10 and 14 contacts), with a ring energy assumed on the loop of 14 | none stated | 211.53 ($+2.30\%$); the tau by the same rule 1401.9 ($-59.7\%$) | **Not met.** Outside the 1% line; the tau fails; the medium does not hold the mechanism (result note §6.3, §6.6) |
| – | same note, tests K1b and K2b | 105 whole powers of the coupling or of 2, 3 and 4, searched | none | none within 1% (nearest 137.04 and 256) | No hit. Chance alone would give about 0.5 among 105 blind tries |

## 5. For Grant

1. **Wording.** Is §0 what you said? It was spoken, so please confirm or correct it in writing.
2. **Tolerance (T5).** Accept the three outcomes and the 0.23% and 1% lines, or name your own.
3. **Tau (T6.2).** Must the same model also get the tau for the criterion to be met?
4. **New characterizations (T3.4).** If a sphere model needs one more measured number (for
   example the ratio of a grain size to the electron's size), is that allowed as a
   characterization, or does it count as fitted?
5. **Stopping rule (T9).** How many frozen attempts, or what date?

*2026-12-23, on question 4.* Grant chose by card (01:18Z) "Put it in as a measured level":
on this branch the electron's weight is an input and is not to be derived from the grain.
Spoken the same minute (machine-transcribed; may be misheard): "I think we can treat the
electron as a calibration." The choice covers that input and a paper test of what could
hold a pattern of that size. It rules on nothing else. Questions 1, 2, 3 and 5 stand as
asked.

## 6. Outside numbers and where they came from

Retrieved 2026-12-21:

- CODATA 2022 (NIST wall chart, physics.nist.gov/cuu/pdf/wall_2022.pdf; Mohr, Newell, Taylor,
  Tiesinga, arXiv:2409.03787): $m_\mu/m_e = 206.768\,2827(46)$;
  $\alpha^{-1} = 137.035\,999\,177(21)$; $G = 6.674\,30(15)\times10^{-11}$ m³ kg⁻¹ s⁻²;
  $m_e = 9.109\,383\,7139(28)\times10^{-31}$ kg; $m_\mu c^2 = 105.658\,3755(23)$ MeV.
- Heavy charged lepton exclusion: $m > 100.8$ GeV at 95% CL (L3; PDG listing S025MS).
- A. O. Barut, "Lepton Mass Formula", Phys. Rev. Lett. 42, 1251 (1979): mass steps of
  $(3/2)\alpha^{-1}n^4 m_e$; predicts a tau at 1786.08 MeV.
- Electron magnetic moment: Fan, Myers, Sukra, Gabrielse, Phys. Rev. Lett. 130, 071801 (2023),
  $g/2 = 1.001\,159\,652\,180\,59(13)$.
- hep-ph/0608150 for the form $3^{n/4}(4\pi)^{1+n}$.

Located but content not read today: Y. Nambu, Prog. Theor. Phys. 7, 595 (1952).

From memory, not retrieved today, and to be retrieved before any attempt is frozen: the tau to
electron mass ratio 3477.23(23) and tau mass 1776.86(12) MeV; the muon lifetime 2.197 µs; the
limit on muon decay to electron plus photon; Koide's relation (Y. Koide, Lett. Nuovo Cimento 34,
201 (1982)).

## 7. Notes on this branch

| Note | What it is |
|---|---|
| `research/2026-12-21_spherical-voxel-program_CHARTER.md` | This charter |
| `research/2026-12-21_calibration-inputs-minimality-audit_note.md` | Audit of the calibration constants: are they justified, are they the minimum, what else is used |
| `research/2026-12-21_vacuum-voxel-hardware-requirements_note.md` | What a sphere-like vacuum cell must do, requirement by requirement, with a kill test for each |
| `research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md` | Grant's rulings of 2026-12-21 in his words, his three questions back, and the srs-versus-lock open question |
| `research/2026-12-21_voxel-size-signal-regimes-planck-length_note.md` | Hypotheses on voxel size, small and large signal, and the Planck length (not rulings) |
| `research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` | Hypotheses on boundary back-reaction, a minimum energy per voxel, partial handoffs; open target "only whole turns detach" (not rulings) |
| `research/2026-12-21_surface-pattern-ruling-and-twist-question_note.md` | Ruling: the electron is a pattern on voxel surfaces. Checks on the twist question and on a (2,3) on a ring of spheres |
| `research/2026-12-21_what-lives-on-a-voxel-surface_note.md` | Hypotheses on what a voxel's surface can carry: spin phase space, surface fields, which whole numbers each allows (not rulings) |
| `research/2026-12-21_two-layer-reading-and-alpha-as-layer-ratio_note.md` | Grant's view that both surface readings hold and are coupled; check of the two-layer suggestion and of α as a layer ratio against the corpus's Cosserat equations (not rulings) |
| `research/2026-12-21_spherical-voxel-derivation-program_note.md` | The ten derivations Grant approved on 2026-12-21, in order, with the format, the freeze rule and the register of results |
| `research/2026-12-21_derivation-01-small-signal-wave-equation_prereg.md` | Derivation 1, frozen part: claim, model, method and pass tests, committed before computing |
| `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md` | Derivation 1, result: FAIL, with one near miss (rotation-only waves on srs). Scripts in its appendix |
| `research/2026-12-21_derivation-01-attempt-2-non-handed-nets_prereg.md` | Derivation 1, follow-up, frozen part: the rotation-only gear model on a net that is not handed, on the mirror image of srs, and on both hands together |
| `research/2026-12-21_derivation-01-attempt-2-non-handed-nets_result.md` | Derivation 1, follow-up, result: FAIL on all three arrangements; sign of the handedness against direction; a corpus comparison that runs the wrong way (its §8). Scripts in its appendix |
| `research/2026-12-21_derivation-02-first-nonlinearity_prereg.md` | Derivation 2, frozen part: the first nonlinearity of the provisional gear medium from contact geometry (rolling and marked points), sign, size and the 7 to 4 ratio, committed before computing |
| `research/2026-12-21_derivation-02-first-nonlinearity_result.md` | Derivation 2, result: not passed. Rolling contact is exactly linear; marked points give a preferred orientation or are left open; where the 7 and the 4 come from; the corpus's 3 to 1 ratio (its §8). Scripts in its appendix |
| `research/2026-12-21_derivation-03-far-field-of-a-winding_prereg.md` | Derivation 3, frozen part: the far field of a hedgehog of the turn field and of a centre of twist in the provisional gear medium, committed before computing |
| `research/2026-12-21_derivation-03-far-field-of-a-winding_result.md` | Derivation 3, result: FAIL. No Coulomb field for either candidate; the balanced gear medium cancels the field of a re-seated contact with its lengthwise turn; a whole turn of one sphere carries no flux; what would have to be true (its §9). Scripts in its appendix |
| `research/2026-12-21_derivation-04-turning-lock_prereg.md` | Derivation 4, frozen part (paper part only): whether the provisional gear medium can hold a time-periodic pattern that does not leak; a swinging and a turning sphere; committed before computing |
| `research/2026-12-21_derivation-04-turning-lock_result.md` | Derivation 4, result of the paper part: open, needs a run. Flat branches and the exact ten-sphere ring vibration; a swinging sphere leaks, a fast-turning sphere does not at first order; what a run would decide (its §6). Scripts in its appendix |
| `research/2026-12-21_derivation-04-turning-lock-run_prereg.md` | Derivation 4, run part, frozen: one standalone time-stepped run on 512 spheres with marked-point springs (turning sphere, swinging control, ring vibration), its validation and pass tests, committed before anything is run |
| `research/2026-12-21_derivation-04-turning-lock-run_result.md` | Derivation 4, run part, result: by the letter of the frozen rule the turning-sphere candidate stands; a finer read-out shows it slowly tipping over, so the label is not earned. A fast-turning sphere does not leak; the full spring tips at every energy; the ring vibration is lost at every amplitude run with marked points. Script and outputs in its appendix |
| `research/2026-12-21_what-derivations-1-to-4-require-of-the-medium_note.md` | One-page stock-take after derivations 1 to 4: what each result requires of the bulk and of the pattern, where the requirements meet and pull apart, why derivation 5 has nothing to act on, and three ways on for Grant to choose between |
| `research/2026-12-21_spoken-discussion-after-the-turning-lock-run_note.md` | Record of eleven points Grant raised aloud after the run (moment and field, motion and the Coulomb field, dark matter and dark energy, shares from packing, a frozen vacuum, handedness, the charged voxel, his toroid, source and load), the answers he was given, and my checks against measurements, this branch and the corpus. The cosmology points are parked at his word. Addition of 2026-12-22 (§14): the last exchange of that evening, on the program's hypothesis in his words, a medium hiding its rest frame, and two speeds under strain |
| `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md` | Frozen part of the wave count and the charge count on the changed medium Grant chose (one number per contact, no zero mark on a sphere): model, method, pass tests and expectations, committed before computing |
| `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md` | Result on that medium: waves pass (exactly two, one speed, no handedness at any wavelength); charge passes only if the number is an angle (a whole-number count in each cell, Coulomb's energy); the rings close into one cell per sphere; the field energy of one unit is the next difficulty. Scripts and outputs in its appendix |
| `research/2026-12-21_contact-pattern-medium-lock-and-mass_prereg.md` | Frozen part of the lock and its mass on that medium: one unit of count as the lock; tests for existence, stability, one energy, free motion and mass; expectations, committed before computing |
| `research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md` | Result: LOCK STANDS; NOT YET A PARTICLE. One unit of count is stable with one energy, but it is held in its cell by a step of a tenth of its energy, is far too heavy at any allowed grain, does not turn and has no motions of its own. The medium identified as compact lattice electrodynamics. Scripts and outputs in its appendix |
| `research/2026-12-22_contact-pattern-medium-whole-turns-and-h_prereg.md` | Frozen part of whole turns and h on that medium: the standard quantum rule put on the angle as one new assumption; tests for a whole count, the tie between the two counts, which count leaves light free, motion and mass; expectations, committed before computing. Not a derivation of the quantum of action |
| `research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md` | Result: WHOLE AND TIED; CELL COUNT RULED OUT, SPHERE COUNT ADMITTED; NOT YET THE ELECTRON'S CHARGE. With the quantum rule the two counts are whole and tied by Dirac's relation, their units multiplying to h. The cell count cannot be the electron's charge (light would gain a rest energy); the sphere count can, but it cannot move, is far too heavy, and needs the contact number to reverse with time. The quantum of action is put in, not derived. Script and output in its appendix |
| `research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_prereg.md` | Frozen part of one angle on each sphere: an angle with its own inertia and a coupling that keeps the no-preferred-zero rule, as one new assumption with two new constants; tests for motion of the count, free light in two states, mass, inertia against rest energy, and the energies of fast electrons; expectations, committed before computing |
| `research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md` | Result: MOVES WITH LIGHT FREE; NOT YET THE ELECTRON'S CHARGE. The sphere's own count moves and its line of flux follows. Light is free only with the angles spread, where it also gains a bend of the ruled sign; with the angles in step the medium is a superconductor. The moving unit is too heavy, its inertia does not know its rest energy, and its energies end. Script and output in its appendix |
| `research/2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md` | Check of the answer given to Grant's question on what is being overlooked: every lock on this branch is one grain wide and a full-scale event, while the electron is neither; what a wide pattern would give, what the medium lacks for it (a second scale), the limit set by the sharpness of the electron's charge, and a suggestion that spin one-half may have to come before the mass. Hypothesis note |
| `research/2026-12-22_topo-kinematic-isomorphism-and-scale_note.md` | Check of two questions from Grant: what Axiom 2's dictionary (the TKI) says about scale and whether it is valid on the contact-pattern medium. It has no length of its own; it puts the electron and a grain-sized lock at one impedance and fifteen orders apart in level; it holds here when the whole number on a contact is the slip; scale work worth doing, in order. Hypothesis note |
| `research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_prereg.md` | Frozen part of spin one-half brought forward: two places where the medium may carry half a unit of turning, the two counts together and the moving count's two-part waves; what a half unit can mean on a net; method; pass tests P1, P2, W1 to W4; kill tests K1 to K3, E1 to E4; expectations, all before computing. Prereg |
| `research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md` | Result: A HALF UNIT IS FOUND IN BOTH PLACES; THE ELECTRON'S SPIN NOT YET IN EITHER. A charge near a pole has a twofold lowest level and levels in groups of 2, 4, 6 on the net, but the pair carries a pole, is far too heavy and does not hold together. The moving charge's waves at the zone corner are two-part, handed, change sign under the net's two half-turns and have g = 2, but are not its lowest states, have one hand at a level, a speed set by the hop and no exclusion. What has to be true, with a published model of the same kind of medium. Result |
| `research/2026-12-22_centre-of-energy-and-virtual-neutral_note.md` | Check of an idea Grant said aloud: a property given to the pattern may belong to its centre, and be a bulk property. The count is a star-point quantity; a unit's energy is all in the surround but within a few grains; the least width of a pattern carrying the half unit as moving energy is the electron's own length. Hypothesis note |
| `research/2026-12-22_electron-bulk-and-local-definitions-problem-and-solution-space_note.md` | Definitions page asked for by Grant: the words for bulk and local with their tests, a framework on four axes, boundary values, each property of the electron, the quantum rule and its picture, the problem space, the solution space, a tag for every result on the branch, twelve unstated assumptions and where the corpus discussed this before. Hypothesis note |
| `research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md` | Electrical-engineering review asked for by Grant before paper work on a locked ring: the medium as a network of free space and as a Josephson array with loop inductance, element values, the tools that apply and what each cannot give, what locking does (a phase transition of the whole medium, the Meissner state; a locked ring holds a whole winding, not a whole unit of flux), where the mapping stops, and four points against the corpus. Hypothesis note; no ruling of his. |
| `research/2026-12-22_back-reaction-of-the-rest-as-origin-of-the-quantum-rule_note.md` | Grant's candidate for the second fork: the quantum rule as the back-reaction of all the other waves on each voxel's surface. What the corpus already holds of it, the published record (stochastic electrodynamics), what it gives exactly on a linear medium, why the whole charge is lost on both counts of this medium, and the tests it would have to pass. One conflict in the corpus recorded (a thermal noise floor against the measured Casimir force). Hypothesis note; no ruling of his. |
| `research/2026-12-22_contact-pattern-medium-small-cluster-exact-levels_prereg.md` | Frozen part of the first way Grant agreed to for extending the work on paper: exact levels of a ring of ten, a star of four and one cell under the quantum rule, with the locking of a lone ring added at his question. Claim, model, method and thirteen pass tests, committed before anything is computed. |
| `research/2026-12-22_contact-pattern-medium-small-cluster-exact-levels_result.md` | Result: THE EARLIER NUMBERS STAND ON SMALL CLUSTERS; A LONE RING OF TEN DOES NOT LOCK AT THE BULK'S EDGE AND HOLDS STEP AT LARGE COUPLING. Holding the field fixed was good to a part in a thousand; the first-order hop is off by 18 to 35 per cent at the edge; a lone ring is locked to 3 parts in 100,000 at the bulk's edge and to about seven tenths at twelve times that coupling. One test failed (a winding is close to a sharp level already at J/U = 2) and one frozen figure was miswritten (recorded, not corrected). |
| `research/2026-12-22_published-results-for-media-of-this-kind_prereg.md` | Frozen part of the second way Grant agreed to: six questions put to the published record on media of this kind (the states of the medium, the order of the locking edge, how light a unit can be, exclusion and two-part waves, a lump held by its own charge, slips of a winding), with the rules for what counts as an answer and what I expect, committed before any search. |
| `research/2026-12-22_published-results-for-media-of-this-kind_result.md` | Result of the survey: FIVE QUESTIONS ANSWERED FOR A NEIGHBOUR, ONE FOR A RING ITSELF. The free-light state is separate; the edge to the in-step state looks continuous (not settled for the closed angle); a light unit needs the medium within 1.7e-30 of that edge and is then ordinary electrodynamics of a spinless charge; the one published route to exclusion and two-part waves is on the cubic lattice and gives four weightless kinds with a tuned speed; the published bands and ring count of the srs net agree with the branch's; a published slip formula reproduces the exact ring to 3 per cent once converted, which shows the earlier failed expectation was a conversion slip. |
| `research/2026-12-22_contact-pattern-medium-back-reaction-of-light-on-the-moving-unit_prereg.md` | Frozen part of a test that follows Grant's questions on the moment and the weight as back reactions and on a carrier wave: the rest energy, inertia and width that the medium's own two light waves add to one moving unit, at second order in the charge, by sums on blocks of the net. Claim, model, method and nine pass tests, committed before anything is computed. |
| `research/2026-12-22_contact-pattern-medium-back-reaction-of-light-on-the-moving-unit_result.md` | Result of that test. Eight tests hold and one fails. The still field adds $0.869\,\alpha$ of rest energy; the jitter of a contact's angle weakens the hop by 0.150 per cent (the factor $F$ of the one-angle step, found again); a wave sent out and taken back adds an inertia of 1.3 to 1.4 $\alpha$, the magnetic energy of the moving charge. Inertia stays 47 to 1,721 times the rest energy, and $10^{16}$ electron weights at the largest grain. The failed test: waves longer than 10 $d$ supply 11 to 14 per cent of the added inertia, not under a tenth; the share follows a plain power of the wavelength, which has no length of its own. |
| `research/2026-12-22_impedance-ratios-geometry-identification-or-coincidence_note.md` | Hypothesis note on three questions Grant asked aloud: what drives the back reaction (the count and its motion, wherever the count sits), whether 4,108 is a sphere number (no; only the ratio $4\pi\alpha$ is physical), and what a materials lens says $\alpha$ could be. Every factor in the impedance relations is sorted into geometry, identification or coincidence. The srs packing fraction against $8\pi\alpha$ (0.94 per cent apart) is tested two ways and left as a coincidence. Three ways a material can fix such a number, with a known case for each. |
| `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_prereg.md` | Frozen part of the step Grant chose on the card: a sign on the hop and on the ring term together, laid on the srs net, tested for whether it exists, what it costs in symmetry and in light, whether it gives exclusion, and what it leaves undone. A changed assumption, stated before computing, with thirteen pass tests. |
| `research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md` | Result: all eleven tests of the claim hold and the two tests of sufficiency fail as expected. The sign can be laid on the srs net with every ring variable still compatible with every other and with every hop (every pair checked on blocks of 256 and 500 spheres), costs nothing in symmetry or in light, and gives exclusion (exchange test $-1$ at every sphere; two units on a star of four have the levels of two particles that cannot share a state). A lone unit's bands and single lowest state are unchanged, and a filled sea ends on surfaces, not at the two-part points. Weight and speed untouched. Whether the medium has the sign is Grant's to rule on. |
| `research/2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_prereg.md` | Frozen part of the step Grant chose on the card after the sign result: chosen rings rest at half a turn, in every pattern that repeats with the cube of eight spheres and forces no cell off rest (thirty-two by pencil), and the question is whether any leaves a filled sea of units with only isolated points at its top where two-part waves leave at one speed. A further changed assumption, stated before computing, with ten pass tests. Names what a charged sea would also need (a background) and corrects the last result's description of the problems as 4-by-4. |
| `research/2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_result.md` | Result: the claim fails, as expected. The list holds thirty-two patterns of six kinds, each a fixed pattern of signs on the hops. For every pattern every filling but one half ends on a surface; at one half the filled and empty levels meet on a surface in three kinds and on lines in three, and at isolated points in none. A lone unit's lowest level rises and is shared by two or four states. Half-turn rings up to the cube do not make the two-part waves the low states. |
| `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_prereg.md` | Frozen part of the step Grant chose on the card after the ring-sign result: a spin on each sphere, in two readings. A: a spin on every sphere whose axes are laid on the contacts, as the source of the sign (pencil result: it is the sign rule exactly, seen through a fixed change of description, with the spins idle). B: the unit carries two states and its label is turned by one angle about each contact it crosses; the question is whether any angle and filling leaves a sea with only isolated points at its top. A changed medium, stated before computing, with thirteen pass tests. |
| `research/2026-12-22_fixed-background-and-a-machian-boundary_note.md` | Check of the answer given to Grant's question "Fixed, like edge of universe, machian boundary?" (21:31Z). An edge cannot neutralise the bulk, since the law tying a unit to its field is local; a closed block has total count exactly zero, which demands a background but does not supply one; on this medium a background has to be a whole number on every sphere, and one unit per sphere (half filling of a two-state sphere) is the cheapest form. The corpus's Machian boundary sets gravity's strength, not charge. A change to how M2 is read if adopted; his to rule on. |
| `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md` | Result. Reading A: A SPIN ON EACH SPHERE GIVES THE SIGN RULE EXACTLY AND ADDS ONLY IDLE STATES (six tests hold on blocks of 256 and 500 spheres; no half turn is forced through a closed block). Reading B: A TWO-STATE UNIT THAT TURNS AT EACH CONTACT DOES NOT LEAVE ONLY POINTS AT THE TOP OF A FILLED SEA. Of 1,680 pairs of angle and filling 1,651 have a surface and none a gap; at half filling, for 29 angles round 109.47 degrees, isolated two-level points appear but at two opposite levels and with two unequal speeds. The frozen check for a surface was too coarse and is named. Extra: three angles at which the turning is undone round every ring. |
| `research/2026-12-22_what-law-gives-the-big-ratio_prereg.md` | Frozen test for the step Grant chose by card on 2026-12-22 23:04Z ("What law gives the big ratio"). Six kinds of law that could give one part in $10^{15}$ from the medium's own numbers (many steps, many parts, a leak through a barrier, closeness to an edge, the size of the whole, an input), what each needs from the medium, and sixteen tests fixed before computing. Reach is reported as arithmetic and is never a pass. Changes nothing in the medium. |
| `research/2026-12-22_what-law-gives-the-big-ratio_result.md` | Result. NO KIND ON THE LIST CAN ACT IN THE MEDIUM AS IT STANDS; A LEAK THROUGH A BARRIER IS THE ONLY KIND THAT REACHES ON THE FINE-STRUCTURE CONSTANT ALONE. Four tests hold, eleven fail, one is reported by its word. The needed exponent is 0.2501 of $1/\alpha$. A ring of ten taken alone leaks at $3.05\times10^{-15}$ of the grain's level, 2.35 times the ceiling, but inside the medium one ring's slip costs $(2\pi)^2\kappa/3$ and the only free slip is a whole turn of one contact (exponent 193.5), which joins nothing. The net's closed loops run 10, 14, 16, 18 with none of 12. Near miss recorded and not leaned on: loops of 10 and 14 by the lone-ring formula give 211.53 ($+2.30\%$ from the muon); the tau fails by a factor of 2.48 and the formula's ring energy on a loop of 14 is not in the medium. Logged in §4 as attempt 1, not met. Nothing is carried into the other notes. |
| `research/2026-12-23_flywheel-saturation-network-equations-and-mapping-to-known-physics_note.md` | Check of the answers given to eight typed questions of Grant's (2026-12-23, 00:09Z to 00:24Z): an inductive flywheel, saturation, the corpus's nonlinear wave equation, quaternions, the network equations, gravity, and whether the work can now be mapped to known physics. The flywheel relates weight and size ($ER = \hbar c/2$) and fixes neither; the wave toy did not show inertia $E/c^2$ for a held pattern; a charge riding the loop would have half the measured moment. Saturation can hold a size only with the slowing sign and a level near $\hbar c/8\pi R^4$; the corpus's yield level is exactly $m_ec^2/8\pi\ell_{node}^3$, so it is the electron's scale put in as an input, and it is $3.4\times10^{-31}$ of the grain's own field. The corpus's nonlinear wave equation has the speeding sign, holds no pattern by the corpus's own tests, and contains no length. The network equations of this branch's medium are written out with three corrections; the bulk maps to known physics exactly and the pattern does not yet. Not his rulings; nothing carried into other notes |
| `research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md` | Consolidation asked for by Grant's questions of 2026-12-23 (00:23Z, 00:24Z, and aloud at 00:34Z). The medium of this branch in four layers, each with its equations of motion, who chose each assumption, and what it is in known physics: the bulk is Maxwell's equations exactly at long wavelength (a capacitor of $\sqrt{32}\,\varepsilon_0d$ on every contact, an inductor of $\sqrt{32}\,\mu_0d$ through every ring); with whole turns and the quantum rule it is compact electrodynamics on a lattice; with an angle on each sphere it is an array of superconducting islands with its own light. Every input in one table: the grain stands where quantum electrodynamics has the electron's weight. The eight things that separate the last layer from the electron's own equation. §9 sets out four senses in which these notes have used the word saturation, a table of every nonlinear element, and a proposed naming rule. No new assumption; nothing carried into other notes |
| `research/2026-12-23_a-ring-that-can-slip-alone_prereg.md` | Frozen test for the step Grant chose by card on 2026-12-23 00:08Z ("A ring that can slip alone"). A fixed list of changes to the medium at one ring of ten: the medium as it stands, nine dead rings round one contact, a ring fully alone, a missing contact, a missing sphere, a ring biased at half a turn (the flywheel reading), and a pole that moves. For each: whether the ring's slip is free, whether it joins two different states of equal energy, whether those are two hands at one place, and the exponent of the leak with no number beyond the fine-structure constant. Reach is a word and never a pass. Declares what was known and estimated before freezing. A changed medium; not a ruling |
| `research/2026-12-23_a-ring-that-can-slip-alone_result.md` | Result. NO CUT GIVES TWO STATES; A HALF-TURN BIAS GIVES THEM IN FORM, PUT IN BY HAND, WITH A LEAK ABOUT $10^{12}$ TIMES TOO STRONG. All eleven frozen tests hold; they are mostly of the form "the medium does not have this". In the medium as it stands no ring slips alone or with up to three neighbours below $13.26\,\kappa$, and there is no second state at rest. Killing the other rings through one contact frees the ring only when all nine are dead (at eight the cost is still $6.2$ to $8.1\,\kappa$), and then the slip is a whole turn of the freed contact and joins a state to itself (exponent 56.4 to 56.6). A ring fully alone has the lone ring's exponent 34.0349 and one state. A missing contact or a missing sphere lowers the rim cost by 18% and frees nothing. A ring biased at half a turn (the flywheel reading) has two different states of equal energy joined by its own slip, but the exponent is 6.62 to 6.85 where 34.28 is needed, each state stands $6.4\ \hbar c/d$ above the medium at rest, and the bias is put in by hand. No member of the family of 5,120 cuts with the bias lies in the band round the needed exponent. Three advance figures of mine were wrong and are set out. No number for the muon is produced. Changes the medium on paper only; nothing is carried into other notes unless Grant rules. |
| `research/2026-12-23_stock-take-after-ten-steps-on-the-contact-pattern-medium_note.md` | Stock-take Grant chose by card on 2026-12-23 01:10Z ("Take stock on one page"). Nothing computed, no assumption changed. One table of the ten paper steps on the contact-pattern medium since the stock-take of 12-21, with what stands and what each closed. One finding runs through all ten: the medium has one length, everything found is one grain wide and weighs at the grain's level, and the electron is at most $1.3\times10^{-15}$ of that. Three routes left to the electron's weight (a leak in two untested forms; the electron's size put in as a characterised level, which turns the program's question into a ratio of two states of one held pattern; his cage round a trapped sphere), how far each kind of statement can be trusted, and everything waiting on him in order of impact. The criterion is not met and no model yet produces a number for it. |
| `research/2026-12-23_where-the-43-kv-level-comes-from-and-what-the-vacuum-data-sheet-gives_note.md` | Hypothesis note on two questions Grant asked aloud on 2026-12-23: where the corpus's 43.65 kV level is derived and whether this branch uses it the same way, and what the Volume 9 vacuum data sheet gives that applies here. Reading and arithmetic only. The level is stated in the corpus and not derived; it equals the electron's rest energy per natural unit of charge exactly; the corpus gives it three jobs that do not agree; this branch had leaned on it as the level a held pattern sits at, which is not the corpus's use. From the data sheet: its $C_0/S$ law is charge over voltage with its level at 511 kV, which settles a choice in the frozen test of the same day; its shear speed falls as the power 1/4; a store that gives way has no largest energy, so a ceiling fixes a current or a voltage and not a weight. Nothing here is a ruling |
| `research/2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_prereg.md` | Frozen test for the step Grant chose by card on 2026-12-23 01:18Z ("Put it in as a measured level"): with the electron's weight an input, what could hold a pattern of that size in a medium whose stores give way at one measured level, and whether it has a second state. Committed before its tests were run; what was worked beforehand is declared in its §6. Paper only. A class of laws (lossless, local, no length, the same for every moving observer), five named laws, three candidates (the field alone at rest, the field alone in motion, the field of a point charge capped by the store) and the measured vacuum; eleven tests, seven reports and one rule. It reopens on paper, on this branch only, the route the corpus closed on 2026-07-08. It is not a ruling that any holder exists |
| `research/2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_result.md` | Result. NOT FOUND IN A LAW WITH NO LENGTH. Ten of the eleven frozen tests hold and the one that fails decides it. Exact: a field cannot hold itself at rest; a store that fills cannot hold a pattern in motion (the corpus's July result, with its reason); a store that gives way is not forbidden, which is his ruled sign. The level alone gives no size. The field of a point charge capped by the corpus's own longitudinal law at its own level has a field energy of 0.106 of the electron; to be the whole electron the level must be 89.69 Schwinger fields, and the published limit from light scattering off light is above $10^{10}$. No candidate has a second state. Reading (mine): the measured level has to be a rate, or come with one. Published figures retrieved 2026-12-23. Nothing here is a ruling |
| `research/2026-12-23_spherical-voxel-working-scripts/INDEX.md` | Index of the working scripts and saved outputs behind this branch's notes, added as new files on Grant's word (typed, 2026-12-23 01:23Z: "Go"): 240 files in the folder beside it, each matched to the note it belongs to. As-run records; nothing was run again and no script was changed. It lists what does not run as saved (seven scripts), the outputs with no saved script (three) and what was left out. Not a result |
| `research/2026-12-23_coupling-between-rings-toroids-and-the-short-circuit_note.md` | Check of the answers given to three questions of Grant's (2026-12-23, 02:33Z to 02:39Z): whether mutual inductance is missing and nonlinear, whether voxels act as toroids, and the short circuit with −1. Coupling between rings is left out by declared choice and is linear by itself; most forms make light handed (held to about $10^{-24}$ at the largest grain, not the $2\times10^{-7}$ first quoted) and the safe forms add a reach of about a grain. The smallest closed loop of flux is the ten rings round one contact (counted); with one whole unit it is the same state as empty space. A short-circuit ball of the electron's length is not what light sees at any colour. All three point to a second kind of wave with a rest frequency. Not a result; nothing frozen |
| `research/2026-12-23_the-electrons-object-defined-from-first-principles_prereg.md` | Definition and tests for the step Grant chose in words on 2026-12-23 02:45Z ("Yes we need to understand the fundamentals first"), committed before its tests were run: what each calculation so far has treated the electron as; one list of ten requirements; four readings of a (2,3) on spheres; his two candidates (the smallest way to carry a (2,3) with spheres; the smallest way to lock one sphere inside); assumptions, thirteen tests, prior work declared. Paper only. Hypothesis level; no ruling. |
| `research/2026-12-23_the-electrons-object-defined-from-first-principles_result.md` | Result. A COUNT WITHOUT A HOLD. All eight tests that could fail hold. A (2,3) is not forced: the frames' sign needs only an odd sum, and (2,3) is the first knotted pair with one; the corpus's two-phase reading carries no sign. Seven spheres in a closed chain is the fewest that can carry it, ten on the net. Four lock a sphere but form no chain; a chain locks a sphere only from seven up, so his two candidates meet at seven round one. Neither simple neighbour law holds the pattern on seven or on ten; ratios to other pairs run 0.355 to 2.468; the object is 4 grains wide. Four rulings asked of Grant. Scripts and outputs in the working-scripts folder. |
| `research/2026-12-23_working-rule-attached-to-the-search-not-the-present-object-or-net_note.md` | Record of Grant's words of 2026-12-23 03:12Z ("we are attached to the search, not the present object/net"), what they answered, my reading, and how it is applied from here: every note says whether its result depends on our net, and a pass that is an identity is labelled bookkeeping. First use: section 9 of the result on the electron's object. Nothing computed. |
| `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_prereg.md` | Test for the step Grant chose by card on 2026-12-23 03:13Z ("Test the cage of seven round one"), committed before its tests were run: the same neighbour law on all fourteen contacts of seven round one, the trapped sphere included; whether the evenly spaced (2,3) is ever at rest; how the trapped sphere acts on the tilt; the cage's resting states and whether any carries two counts; eight and twelve round one beside it. Paper only. Not on the net. Hypothesis level; no ruling. |
| `research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md` | Result. By the letter of the rule fixed beforehand HELD IN ONE CASE, because one test (K5) fails as worded; not earned and not claimed. My reading: BROKEN. The trapped sphere cannot feel an evenly spaced (2,3) and pushes it off all the same; under two laws the cage's only resting state is all eight frames agreeing; with a sign built into a contact the only state is that one turn, about one axis, gathered beside the contact. The bare chain of seven holds one whole turn and small counts; the trapped sphere removes them. Eight and twelve round one the same. Rolling contact, which knows the direction of a contact, was not used. Not on the net. Scripts and outputs in the working-scripts folder. |
| `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_prereg.md` | Test for the step Grant chose by card on 2026-12-23 11:41Z ("Same cage, with rolling contact"), committed before its tests were run: the first medium's no-slide rule on every contact of seven and of eight round one, an exact count of the free turning motions with centres held and with centres free, twist free and gripped. The answer to the two main tests was worked by head beforehand and is declared (an odd chain locks, as a ring of gears does). Paper only. Not on the net. Hypothesis level; no ruling. |
| `research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md` | Result. LOCKED AT SEVEN, ONE MOTION LEFT AT EIGHT (the three pass tests had been worked by head beforehand and are declared so). With rolling contact no sphere of seven round one can turn; in eight round one each outer sphere can spin about its line to the centre, alternately. The trapped sphere is what locks, the reverse of its part under the law of agreement. The lock survives with the centres free. It goes by odd and even (three, five, seven, nine lock; four, six, eight, ten keep one motion), not by the cage's shape, and seven is not the smallest: six round one in two triangles pins the place and stops all turning. My reading: the lock holds any pattern, chooses none and gives it no energy. The srs net has only even closed chains, so nothing on it locks this way. Not on the net. Scripts and outputs in the working-scripts folder. |
| `research/2026-12-23_volume-9-on-transducers-memristors-ports-and-network-equations-a-review_note.md` | Read-only review asked for before the next paper step: what Volume 9 prints on transducers, memristors, the element at a contact, stored energy, ports and network equations, checked against textbook device physics and the cage results. The transducer is a dictionary and is ratified as not a mechanism; its one mechanism reading (charge from moving plates) is set against Kelvin-probe practice under Rule 10. The corpus memristor is a lag that forgets; the ratified split into what persists and what crosses is his "before and after". Ports: four a node in the text, three on the srs net; the electron as one open port and two closed, a fourth channel under an open fork. The network equations are printed as forms and do not yet close on an electron. A lock and a short are opposite ends. Forty-six corpus lines quoted. |
| `research/2026-12-23_what-a-locked-cage-can-store-a-contact-that-re-seats-and-what-is-kept_prereg.md` | Test for the step Grant started in spoken words on 2026-12-23 13:18Z, committed before its tests were run: each rolling contact made a spring between two seats that may re-seat by a step of assumed length, and a count of the strain patterns a cage then keeps, alone and with its centres held. Three of the four tests follow by head from counts already on the branch and are declared so; the fourth (whether a single step stays put) is not known beforehand. The step length is not derived. |
| `research/2026-12-23_what-a-locked-cage-can-store-a-contact-that-re-seats-and-what-is-kept_result.md` | Result. STORES NOTHING ALONE, STORES AGAINST A HOLD, ONE STEP HOLDS (three of the four tests had been worked by head and are declared so). A chain of seven round one with rolling contacts is exactly balanced, so any re-seat is taken up by the spheres and no strain is kept; with centres held it keeps four states, each pressing on the hold with a shear-like force pair; a single step stays put under the let-go rule assumed. Eight round one keeps one state alone, the ring of gears with a mismatch wound in, and is not locked. Storing alone needs more touches than a chain round one has (three states a touch; five spheres is the smallest cluster) or gripped twist. No ratio is fixed and the step is a new length. |
| `research/2026-12-23_roll-and-agree-together-on-the-cage-is-a-wound-pattern-kept-and-what-does-it-weigh_prereg.md` | Test for the step Grant chose by card on 2026-12-23 14:00Z, committed before its tests were run: the frame law of agreement and the rolling rule on the same cage, the frame being the sphere's own orientation. Declared beforehand: under exact rolling every pattern is kept, so the question is which patterns are kept with no force in any contact; a family of plain windings with the trapped sphere a half turn from each is constructed by head; and both rules together cannot be the law of the whole medium's turning, by the first derivation's bound on a grip that gives light a rest frequency. |
| `research/2026-12-23_roll-and-agree-together-on-the-cage-kept-by-rolling-weighed-by-agreement-and-nothing-picked_result.md` | Result. KEPT BY ROLLING, WEIGHED BY AGREEMENT, WHICH AGREEMENT ALONE LETS GO. With rolling and the frame law together on seven round one, under the reading that the frame is the sphere's own orientation, wound patterns of one, two and three turns press on no contact, weigh 16.64, 22.56 and 27.31 J, are let go by agreement alone and are held by rolling once its grip is above 7 to 122 times the agreement strength. Nothing picks them: a search found 1,256 groups of no-load patterns at 84 energies from 6 to 28 J, many in continuous families, the lightest one sphere turned half round; the list is known to be incomplete. The (2,3) of the earlier notes is not no-load; a cage alone could hold it only if some contacts pull. Eight keeps the patterns of one and two turns and not three or four. With both rules every small turn of a cage costs, which for a medium would give light a rest frequency. Nothing is carried into the other notes. |
| `research/2026-12-23_what-picks-one-pattern-on-the-cage-whole-turns-the-sign-and-other-candidate-rules_prereg.md` | Test note, committed before its tests are run (Grant's card choice of 15:04Z: "What picks one pattern"). Candidate rules of choice among the patterns the cage keeps: leans on no contact, each contact at rest, lightest, single, sign reversed round the chain, even round the chain. Declared beforehand: whole turns of a frame count only as odd or even, so "whole turns" and "the sign" are one rule on this object; the lightest no-load pattern already stored is one sphere turned half round; the even no-load patterns sorted by head. Lines V1 to V6 and S1. Its section 8 records his spoken question of 15:13Z on why a (2,3) could be required for a lock, with a check. |
| `research/2026-12-23_what-picks-one-pattern-on-the-cage-the-sign-and-least-weight-pick-one-on-an-incomplete-list_result.md` | Result. THE SIGN AND LEAST WEIGHT PICK ONE, ON AN INCOMPLETE LIST; WITHOUT THE SIGN THE LIGHTEST IS ONE SPHERE TURNED HALF ROUND. On frames, whole turns round a chain count only as odd or even, which is the sign, and that one rule cuts 4,517 groups of no-load patterns to 18 single patterns with separate weights, 14.34 to 27.31 J. The lightest is lopsided and is not a wound pattern; the pattern wound once (16.64 J) is picked only when evenness is added by hand, and no arrangement of seven can be even in space. The search of 12,000 starts never reached the wound-once pattern nor all agreeing, so "lightest" holds only among what it reaches; no pattern with the sign can weigh less than 5.45 J. No pattern with the sign rests under agreement alone. Nothing is carried into the other notes. |
| `research/2026-12-23_which-packing-gives-bulk-twice-shear-the-moduli-of-touching-spheres-on-five-nets_prereg.md` | Test note, committed before its tests are run (Grant's typed words of 15:22Z and 15:27Z, top priority: "So we don't have a chosen lattice, we have a derived lattice from observed material properties."). The elastic constants of equal touching spheres with a four-stiffness contact on the face-centred, body-centred, simple cubic, diamond and srs nets, and where the bulk modulus is twice the shear modulus with the net the same in every direction. Declared beforehand by head: where spheres follow the average strain the ratio is (10/3)/(2 + 3r), free of packing fraction and capped at 5/3. The target itself is the corpus's, listed there as imported from general relativity; whether general relativity requires it is not tested. Lines N1 to N5 and S1. |
| `research/2026-12-23_which-packing-gives-bulk-twice-shear-not-by-packing-fraction-and-on-none-of-five-nets-while-direction-free_result.md` | Result: NOT BY PACKING FRACTION; NOT REACHED ON ANY OF THE FIVE NETS. Where spheres move with the average strain the bulk-to-shear ratio is (10/3)/(2 + 3r), free of the packing fraction and of the number of contacts and at most 5/3; the corpus's 2 lies above that cap. On the five nets, being the same in every direction forces Poisson's ratio to zero (four nets) or below zero (srs), for any non-negative stiffnesses; no set of stiffnesses gives the bulk twice the shear there. Added afterwards and labelled so: closed forms for diamond and srs; as an average over directions srs reaches 2 with an ordinary contact and a weak grip on turning (about 0.023 to 0.033 of k_n d^2), a knob set by the target and not derived. Published work on uneven packings, looked up after the tests: bulk follows the average strain, shear does not, and the ratio there is not capped. Three questions for Grant. Not a ruling. |
| `research/2026-12-23_bulk-twice-shear-in-uneven-packings-what-published-simulations-give_note.md` | Reading note, no computation. Published simulations of uneven packings of rough equal beads (read through a tool) give a Poisson's ratio near 0.3 only for loosely braced packings, about four and a half contacts to a sphere at low pressure, and about 0.1 for well braced ones; the authors state that the moduli follow the number of contacts and not the packing fraction. So the corpus's 2/7 lies inside the published range at its loose end, on a line through pressure, contacts and sliding stiffness, not at one packing. Begun as the recommended next step before Grant chose. Not a ruling. |
| `research/2026-12-23_do-the-spheres-move-where-each-step-holds-the-sphere-centres-and-where-it-frees-them_note.md` | Note on the branch's own steps, no computation. Grant's spoken words of 16:02Z to 16:03Z ("Do the spheres move?", "Sounds like this might be somewhere where we're making an assumption."). A table of every step by whether it holds the sphere centres, frees them, or has no place for them: every step on light, charge, the lock and the cage held them or left them out; only the bulk-to-shear step and three earlier cases freed them. Three senses of "move" and what each does to the bulk-to-shear result (held or free; following the average strain or not, which was solved and not assumed; regular or uneven). Three ways one model could answer (never, freely, heavily) with the cost of each. Three questions for Grant. Not a ruling. |
| `research/2026-12-23_where-an-uneven-packing-could-come-from-forming-under-strain-spin-the-hand-and-scale_note.md` | Record of Grant's spoken remarks of 16:04Z to 16:07Z, with a check of what he was answered; no computation. His hypothesis: the uneven packing comes from the material forming under strain, where there has been spin; "at what scale? And we do have the weak parity violation."; "a low frequency bulk response"; "a preferred direction of circulation on the push-pull. Curl, so to speak." Checks: spin gives an axis and not a hand; a pressed packing needs a standing stress; a handed bulk is quiet for long sideways waves by itself; the weak force's handedness is total, which a small effect cannot give. Formation stays set aside as he said on 2026-12-21. Not a ruling. |
| `research/2026-12-23_a-trapped-wave-on-the-inner-voxels-surface-the-object-defined-before-any-test_prereg.md` | Definition asked for by Grant in typed words on 2026-12-23 14:07Z, with its first tests fixed and nothing worked: a wave on the trapped sphere's surface inside a locked cage, in two readings (the surface shearing within itself, whose lowest pattern is the rigid turning used so far; and one number at each point), the contacts as held points, and the patterns the cage does not touch. Added at his spoken word before it was committed: the balance of the wave's outward push against the bulk's (three cases, weights as a power of the pattern's pure number), the absolute value as the calibration, and the test a moving pattern must pass (not yet applicable: the pattern has no way to move). Declared: one surface cannot hold a (2,3) as two windings; the surface speed, the contact size and what the bulk pushes with are not derived; low patterns stand in ratios near one; a wave at the speed of light makes the cavity the electron's size, not the grain's. Dated addition the same day, at his spoken word and before any test was worked: what each kind of wave on the surface predicts (twisting; squeezing mixed with in-and-out; one number at each point), with three more tests fixed. |
| `research/2026-12-23_a-trapped-wave-on-the-inner-voxels-surface-what-the-cage-picks-and-what-it-does-not_result.md` | Result. THE CAGE PICKS A WHOLE NUMBER AND NO SCALE, AND THE CAGE ALONE DOES NOT PUSH BACK. Each kind of wave on the trapped sphere has patterns the cage does not touch, beginning at a level set by the number of contacts and whether they are opposite (twisting 7, one number 4, mixed 11 on seven round one; 3, 2 and 5 on the antiprism). Seven round one alone takes up a swelling with no force in 201 of 201 arrangements; eight pushes back in 201 of 201. Neighbouring untouched patterns weigh within a factor of 1.1 to 1.4, nearer still with a balance; nothing near the muon's ratio, which was not tested. One count (the mixed kind) fails by its letter in 1 arrangement of 201, where two contacts are 0.04 of a degree short of opposite; the verdict line on the kinds is not awarded. The moving-pattern test is not yet applicable. The rates agree with a published table for thin shells. Nothing is carried into the other notes. |
| `research/2026-12-22_ten-spheres-trapped-sphere-tetrahedron-and-23_note.md` | Hypothesis note on seven questions Grant asked in one burst: the tightest and best-balanced ten spheres (checked against the published clusters), what sits inside the ring of ten (a contact of the mirror-image net; a sphere of it inside each cell), whether equal spheres force ten (no), how a wave on a tetrahedron has the (2,3) relation (exact; the net's repeating unit is a tetrahedron's frame and the paired waves of the spin step are that case), a spinning tetrahedron as the electron (property by property), and the moment and weight as back reaction or as a beat. |
| `research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md` | The fast-electron test that removed $\ell_{node}$ as the grain |
| `research/2026-12-21_voxel-pitch-ruling-site-map_note.md` | The canon lines the ruling touches (list only) |

Scope that still holds: new notes only on this branch. No existing file edited, no PR, no merge,
no engine or simulation run without Grant's GO.
