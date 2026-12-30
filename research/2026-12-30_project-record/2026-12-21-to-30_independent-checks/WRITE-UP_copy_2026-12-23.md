# Independent audit of the spherical-voxel branch results

Dec 23, 2026 · Grant

Nothing checked on the branch was found to be invented, and every frozen verdict that was audited reproduces from code written without sight of the answers. What does not hold is narrower. Most of the tests that passed could not have failed, about twenty statements are wrong in a detail, nearly thirty say more than the work supports, and one headline contradicts its own frozen rule.

The audit covers branch `analysis/voxel-pitch-kill-tests` of AVE-Core at commit `2c228c7`, with the saved scripts and outputs in the project’s files. It read and reran only.

| What was checked | How much | Outcome |
| --- | --- | --- |
| Frozen results audited | 14 of 19: 13 re-derived blind and the survey checked against its sources. Also the equations-of-motion note and the wave toy | Every frozen verdict reproduces. One headline misstates its own rule |
| Corpus quotations | 405 strings, 509 citations | All that could be tested are present at the commit cited. One string is too short to test |
| Papers and measured bounds | 11 surveyed papers, 65 other sources | No invented source among those checked |
| Numbers in the notes | About 250 | No sign of an invented one. A few could not be reproduced or checked |
| Faults reported by the first checkers | Every one of medium weight or more | Challenged by a second checker. None was refuted |

## What does not hold as stated

Six findings bear on what the branch can claim. The tables under them list the faults found in the result notes. Those of medium weight or more went to a second checker, who tried and failed to refute them. The smaller ones were not challenged. Faults in sources and in numbers are in their own sections further down.

1. **Most passes could not have failed.** They follow from what was put in and would hold on any net of this kind. The next section sorts them.
2. **“No handedness at all” holds only for the energy as frozen.** A generic coupling between neighbouring rings, which nothing in the medium forbids, makes light handed at first order. A few special couplings do not. The frozen test’s own mark is kept only if that coupling is below about 2e-7 of a ring’s own term. Measured polarization of light needs it below about 5e-24 at the allowed grain, by the second checker’s order-of-magnitude estimate.
3. **The wave toy’s push test does not show inertia emerging.** Its outcome follows from the frequency relation that was put in by hand.
4. **The spin one-half sign is a shift, not a turn.** The −1 found in the moving waves is the phase of a shift by one cube side. A literal full turn of the net gives +1.
5. **The moving charge’s weight is not shown “for every J and I”.** It is shown to first order, below an estimated edge. The light-free state lasts further, with a rest energy about half the first-order value.
6. **One headline contradicts its frozen rule.** The small-cluster result says the earlier numbers stand. By the letter of its rule two tests fail.

### Wrong

| Result | Statement | What is true |
| --- | --- | --- |
| Charge count, section 4.5 | On a block the energy depends on where the two counts are “and not on the row” | On a closed block it also depends on which way round the block the row of whole turns goes |
| Exclusion sign | The pair rule was “checked against direct multiplication on 2,000 random pairs” | The code compares two parity formulas with each other. The audit multiplied the pairs out, and they agree |
| Spin on each sphere | “One of the speeds across the lines is only 0.021” | The figure is set by the directions sampled. Across a line the speed runs from 1.155 near the centre down to 0 at P |
| One angle on each sphere | The largest group speed sits at a straight-line crossing | It sits where all four levels are distinct. The value, √(8/3), is right |
| Wave toy | A free packet pushed to gamma 3 “spreads 1.61 times” | 1.56. The 1.61 came from a stray part running round a ring that was too short. “No contraction” stands, since contraction would give 0.33 |
| Wave toy | Four frozen expectations missed, “one row each” | T4 missed in six rows, as the summary’s own T4 line says. One of the six misses only because the ring was too short |
| Derivation 1 | The lengthwise wave speed squared is 17/92 | Only at the inertia ratio 1/10. In general it is (1 + 24b)/(4 + 144b) |
| Derivation 1 | Largest handedness figure 0.13 | 0.144 |
| Derivation 1 | The corpus ratio 10/3 is “not those of touching spheres with any positive contact stiffness” | Does not follow. Weakly gripped srs has a ratio of about 5: 3.3 on \[100\] and 6.8 on \[111\] |
| Back reaction | Inertia sent and taken back: limits 1.49, 1.44, 1.32 α, which is 1.65 to 1.47 times the still energy | The error falls as 1/L, not 1/L². The limits are 1.57, 1.50, 1.38 α and the like-for-like ratio is 1.80 to 1.59. The note understates the effect |
| Back reaction | The share by wavelength follows one power, and “a pure power has no length in it” | True of the jitter part only. The total is a 1/w² part plus a 1/w part that cross at a length set by the hop. No slow envelope appears, so the conclusion stands |
| Ring that slips alone | Test B1 on 500 spheres “reached 1 after 7 minors” | Does not repeat. The rerun passes by the frozen fallback instead |

### Says more than the work supports

| Result | Statement | What the work supports |
| --- | --- | --- |
| Two waves | “No handedness at all” | True of the frozen energy. A generic ring-to-ring coupling ε splits the two waves by a fraction 3√2 ε kd or √2 ε kd of their frequency. A few couplings give none. The one-screen summary has no such caveat |
| Whole turns and h | Dirac’s relation between the two units “comes out of the medium”; row W4 is marked “follows” | The note says h is put in, but not that these passes could not have failed. One quarter comes out on any net whose long-wave limit is the same in all directions. W4, whole units handed from matter to matter, is given no reason, and the rule as frozen is on the contact number only |
| Equations of motion | “The same theory” as a bench array of superconducting islands | A bench array’s field is not periodic in flux, so it has no ring step and no pole. Classically the two agree below half a turn |
| Equations of motion | Coulomb’s law marked “exact, given P” | The count is exact. The force is Coulomb’s at long range. At about 2.5 d the differences in potential are off by up to 20 per cent, in either direction by axis |
| Equations of motion | “One speed in every direction” | Leading order. The first correction depends on direction |
| Spin one-half | “In every algebraic respect it is spin one-half”; “a full turn reverses the sign” | The sign is a shift phase carried by every state at that wave vector, for any hop model on this net |
| Spin one-half | A half unit is found at a pole “by P1 and P2” | P2 is also met by a whole unit. P1 with P2 does separate the two, but P1 is fixed by putting in one unit. The evidence is the levels in groups of 2, 4, 6, which the note also cites and the audit confirms |
| Spin one-half | Level spacing matches a round box “to 0.1 per cent” | One ratio, at block sizes from 8 up. The others are 0.4 to 1.4 per cent off |
| One angle on each sphere | Rest energy above the field energy “for every J and I”; span under twice the rest energy | First order, up to an estimated edge J = U/6. At J = 0.23 U the state is still light-free, the rest energy is about half the first-order value and the span about ten times it. Still far below the 204,500 needed |
| Wave toy | The push test gives inertia equal to rest energy over c² | A valid solution of the pushed line, but its outcome follows from the relation put in. The summary does not say the push is entered as a drift of wave number |
| Wave toy | Speeds in three directions differ 0.028 and 2.8 per cent | That is for √(ω² − μ²)/q. The speed a packet travels at differs 0.097 and 8.8 per cent. T2 still passes, narrowly |
| Wave toy | Push from rest: 1.0007 to 1.0009 at width 16 L, and the formula gives 1.15 at width L | 1.0009 is from the after-the-fact run; the frozen run gave 0.9878. The formula gives 1.25 at width L; 1.15 is the measured value |
| The lock | Block steps 1.366, 1.647, 1.989 are attributed to the far unit | They depend on which of three equal routes the row of whole turns takes on the closed block |
| Derivation 1 | “Always three long waves” in the one-screen summary | The note’s own table carries an exception for srs that the summary drops. The overall fail stands |
| Derivation 4 run | “The exact confined vibration is a property of the rolling reading alone” | Partly upheld. The bare pattern is shown not to be a solution with marked points. Other starting shapes were not tried, as a later section of the note says |
| Derivation 4 run | Ratio 0.866 for the slide-only case; leak 0.1 per cent per turn at one to two band tops | One draw from a spread of 0.87 to 0.94. The leak figure holds at 1.3 band tops; at 1.9 it is 0.015 per cent |
| Back reaction | Inertia differs from rest energy by 47 to 1,721 times | For the two frozen values of U. At other allowed values the two are equal by choice, as the one-angle note already tabulates |
| Ring that slips alone | Loosening the grip thickens the barrier “only up to 25” | True of the family tested, dead rings through one contact. Other choices keep the two states and pass the needed 34 |

### Saved checks that cannot fail as coded, or fall short

| Result | Check | Finding |
| --- | --- | --- |
| Exclusion sign | Test X4 | Multiplies an operator by its own inverse, so it passes any marking, even a nonsense one. X4 itself is true: the audit built the honest product and it holds on every cell |
| Exclusion sign | Test X6, the row-match flag | A tautology as coded. The claim holds |
| Equations of motion | The capacitor and inductor cross-check | An identity of the note’s own formulas. α cancels by construction |
| Back reaction | Agreement of the three smallest wave vectors to 1e-13 | The three are equivalent by symmetry, so it tests round-off only |
| Two waves | The saved check behind K3 | Slightly short: it excludes a pure shift only. K3 holds in the audit’s fuller check |

## Passes that could not have failed

Most of the tests that passed follow from what was put into the model and would pass on any net of this kind. They show the bookkeeping is right. They are not evidence for the srs net or for the object built on it. The table sorts each result’s tests into those that could not have failed and those that could.

| Result | Could not have failed | Could have failed |
| --- | --- | --- |
| Two waves, one speed | T2 (sideways) follows from having no zero mark. T3 (no third wave) is a count. T4 (one speed in all directions) follows from cubic symmetry with all rings alike | Exactly two waves at every wave vector, and T5 (no handedness, for the frozen energy). The ring and cell counts K1 to K3 are real properties of srs |
| Charge count | F1, F3, F4 and F5, once the contact number is assumed to be an angle | F2: Coulomb’s law within the threshold from 8 d out. It must hold far enough out, so the content is that 8 d is far enough |
| The lock | L1 to L4, close to certain once whole turns are put in. U1, U2 and L5 fail by construction or are fixed by the model, as the frozen note predicted. The note says “forced” in its body, not in its headline | Only the size of the near corrections in L4 and the convergence check in L3 |
| Whole turns and h | H1 (whole charge) and the value in H2 (the product of the two units, one quarter). The audit got one quarter on cubic, fcc, Kelvin and diamond nets as well | How closely H2 is met at 8 d, a weak test. H4, a real comparison with a foreseeable outcome |
| One angle on each sphere | S1: the assumption is a charge hop by construction. S3, mostly: the rule on outward sums forbids the term while the counts are gapped | S5, which fails and alone settles “not yet the electron’s charge”. The largest group speed, which refuted the frozen expectation |
| Spin one-half | W1 and W3, forced by the net’s symmetry for any hop model. W2 as well, except at exactly tuned hops. The value in P1. K1 fails by construction and K3 cannot pass | The levels in groups of 2, 4, 6 at a pole, which separate a half unit from a whole one |
| Exclusion sign | Nearly all of X1 to X7. They hold on any three-contact net once a marking exists, and a marking exists on any net | X8, a small genuine calculation. Y2 and Y3, facts of the net, which fail |
| A spin on each sphere | A2 to A5, once A1 holds. B1, B2 and B4, by construction | A1 (an assignment of axes exists, exactly six of them) and A6 (the sign over a wrapping sheet). B5, which fails |
| Equations of motion | D Kᵀ = 0, for any correctly built ring table on any net. Contacts minus ranks = 3 is the shape of a closed block | The ranks themselves, 126 and 248 on the two blocks in the note. The rule behind them held on four further block sizes |
| Wave toy | The push test, the rhythm and the ripple follow from the frequency relation put in. The kink’s contraction follows from the equation put in for it | The misses: T3, T4, T5 and T7 were real misses of frozen numbers, honestly reported. All four were faults of the expectation or the readout, none of the relation |
| Back reaction | B5 follows from the grain-scale input. B1’s bound is 15 times loose. B3’s pass is set by the two frozen values of U | B4 (no wide part), which fails. B2, B6 and V3 could also have failed and hold, with loose or narrow margins |
| Ring that slips alone | G2, the first half of G1, and C1 at nine rings | A2, B1, C1 below nine rings, C2, D1, E1, E2, F1, F2 and the second half of G1, all met with a wide margin |

Where a note says a pass was built in, that is recorded in its report. Several do say so in the body and not in the headline.

## Results reported as passed

All ten reproduce. For the nine with a frozen file, a checker built the tests from that file alone, reached its own verdict on every test, and then reran the saved scripts. The equations-of-motion note has no frozen file, so its checker worked from the note before opening the saved script. On the wave toy the blind work did not foresee the T3 miss. The last column gives what the audit adds to the reported verdict.

| Result | Reported verdict | Re-derived blind | Saved scripts rerun | What the audit adds |
| --- | --- | --- | --- | --- |
| Two waves, one speed | Waves pass | K1 to K3 and T1 to T5 all pass. c² = 32 κd²/ρ exactly; ω² = 30 − 24 cosX cosY cosZ − 2Σcos2X; the grain bound 5e-28 m was recomputed after reading the result | Identical apart from one round-off figure | “No handedness” is not protected: a generic coupling that the frozen energy leaves out removes it. Three of five wave tests could not have failed |
| Charge count | Passes only with the angle | Confirmed. Coulomb’s law within 0.74 per cent from 8 d out; lattice sum 0.782197 | Three files byte for byte, one to round-off, one diagnostic differs | One sentence on the periodic block is wrong. Four of five passes are identities once the angle is assumed |
| The lock and its mass | Lock stands; not yet a particle | L1 to L4 hold, U1, U2 and L5 fail. Energy 15.43995 κ; step π²/6; 0.8688 αħc/d; grain 2.448 fm for the electron’s rest energy | Byte for byte, one to round-off | Five small slips and one disclosed departure from the frozen method. The lock’s passes were close to certain once whole turns were put in |
| Whole turns and h | Whole and tied | All six verdicts: H1, H2, H4 hold; H3, H5, H6 fail | Byte for byte | “Whole and tied” could not have failed. The product one quarter comes out on four other nets |
| One angle on each sphere | Moves with light free; not yet the electron’s charge | All six verdicts. Inertia coefficient 1/2 in every direction tried; top speed √(8/3); 671 fm by choice | Byte for byte | The weight and span claims are first order only. S5 alone carries “not yet” |
| Spin one-half | A half unit in both places; the electron’s spin in neither | All 13 tests as reported. Levels to 14 digits; v² = 2/3 exactly; moment ratio 0.985 to 1.015 | 300 numbers, largest difference 2.6e-13 | The moving-wave sign is a shift phase. The pole test P2 alone cannot tell a half unit from a whole one |
| Exclusion sign | Eleven tests hold, two fail | 11 of 13 hold; Y2 and Y3 fail, as reported | Byte for byte | The saved X4 check cannot fail. Nearly all the X tests are identities on any three-contact net |
| A spin on each sphere | First reading passes six tests; second fails B5 | Confirmed, both readings | Identical. Two outputs have no script | In the first reading A1 and A6 are the two tests with content. One speed figure is a sampling artefact |
| Equations of motion | D Kᵀ = 0; Maxwell at long wavelength | Own construction before opening the saved script: confirmed on six block sizes. Two waves degenerate at every wave vector; capacitor and inductor √32 | Byte for byte | D Kᵀ = 0 holds on any net. Three wordings too strong, and one cross-check cannot fail |
| Wave toy | Five of nine as expected, four missed | Own real-space stepper, with the push as a true force term, agrees to the printed digits except where the short ring distorts the run and at gamma 10 | Text identical | One figure wrong (1.61 is 1.56). The push test follows from the relation put in |

The wave toy is not on the branch. Its reported results were taken from the project’s record of the run.

## Results reported as failed or negative

Six were rechecked and their outcomes are confirmed, with the small-cluster headline corrected as shown. No reported failure is overturned. Two are narrowed: the one-angle weight test is shown to fail only in first order, and some of derivation 1’s supporting statements are too broad.

| Result | Reported verdict | Re-derived blind | Saved scripts rerun | What the audit adds |
| --- | --- | --- | --- | --- |
| Derivation 1, wave equation | Fail | Confirmed, and proved, with centres free, for any positive normal contact stiffness. The near miss c² = k\_t d⁴/16I is exact. Handedness 1/(4√2) on \[100\] and 5/(12√2) on \[111\]; grain bound about 1e-50 m | No outputs were saved; regenerated | Several supporting statements are wrong or too strong |
| Derivation 3, far field | Fail | Confirmed. The cancellation was found independently | Byte for byte | Three small wording slips |
| Derivation 4, the time-stepped run | Stands by the letter, not earned: the axis tips | Confirmed by an independent stepper, both the letter and the reservation | Saved cases replayed, bit for bit apart from run time | Seven supporting statements are weak or go beyond what was run. One ratio is not converged |
| Small clusters | “The earlier numbers stand”; one test failed | Every quoted number holds as computed | Three scripts reproduce unchanged; the fourth needed one path repointed | By the letter two tests fail. The note says two of its figures are not converged, and the audit gives the converged values. “Six to twelve times” is roughly four to eight |
| Back reaction | Eight tests pass; B4, no wide part, fails | Confirmed | All four within 1e-12 | An extrapolation is 4 to 5 per cent low. One argument is wrong for the total. B3’s pass is set by the inputs |
| Ring that slips alone | Eleven tests hold; two states only by a half turn put in by hand | Confirmed | Verdicts and energies match once the helper is copied in and its paths repointed | One sentence is true only of the family tested |

The reading of the back-reaction and ring results is unchanged: no wide part appears, and the biased ring’s two states exist only because a half turn is put in by hand.

## Sources: corpus quotes, cited papers, measured bounds

No invented source was found among those checked. Every corpus quotation that could be tested is in the corpus, every surveyed paper exists, and no checked bound was made up. Seven statements about sources are wrong or leave out something that matters. A few smaller ones are in the reports.

| What was checked | Count | Result |
| --- | --- | --- |
| Corpus citations (file and line) | 509, in 177 files | Every file exists at the commit the notes cite (`73e324b5`) |
| Quoted corpus strings | 405 | All that could be tested are present; one is too short to test. 394 are word for word at the cited line; four citations are one line off; no quoted text differs |
| Papers in the published-results survey | 11 | All exist; the short quotations check against the papers |
| Other cited papers and measured bounds | 145 listed | 65 checked against the source, none made up; 4 checked for existence only; 76 standard results named from memory were not checked |

**Wrong**

- **Survey note, section 2.6.** The note says the published slip formula matches the exact ring of ten “to 3 per cent”. The converged splitting is 1.9 to 2 times smaller than the formula gives. The 3 per cent came from an unconverged calculation and from two columns divided by different energies.
- **Jitter amplitude.** The centre-of-energy note gives the electron’s jitter amplitude as its own length (ħ/mc). It is half that, as the flywheel note has it. The phrase was quoted faithfully from Wikipedia, and nothing downstream depends on it.

**Leaves out something that matters**

- **Levin and Wen.** The survey lists massless electrons under “they name as open”. The authors say the problem “can also be overcome” in other models, though not in this construction.
- **Q-balls.** The survey says there is classically no lower limit on the charge. That is not true for every potential. The other cited paper has a least charge for its potential.
- **Baig and co-authors.** Their scaling was done at one coupling, e² = 5, about 55 times the branch’s 4πα. The survey also omits Cruz’s remark that the edge may be first order.
- **Two corpus quotations.** The hardware note (section 8, row 2) omits the corpus’s own split of the two responses by sector. The kill-tests note (section 4.1) omits the corpus’s scattering-radius argument on the line it quotes. In the hardware note the omitted split answers one of the two conflicts that row reports, and the other stands. The kill-tests omission is not shown to change its conclusion.

**Bounds that have since tightened** (the notes’ figures were true when published)

| Bound | In the notes | Current |
| --- | --- | --- |
| MEG II, muon to electron and photon | 4e-13 | 1.5e-13 |
| VIP-2, exclusion violation | 4.2e-29 | 4.3e-30 (2022, preliminary, at 90 per cent confidence; the earlier figure is at 99.7) |
| Tau mass (MeV) | 1776.86 | 1776.93 |

The LEP side of the Hohensee limit is 1.2e-11, where a note has 6e-12.

## Numbers recomputed across the notes

About 250 numbers in the notes were recomputed from constants and geometry. No sign of an invented one was found, and a few could not be reproduced or checked. Ten statements built on them are wrong or too strong, and one row gives converged values for figures a note itself calls unconverged. Each was challenged by a second checker and stood, in whole or in part.

| Note | Statement | What recomputing gives |
| --- | --- | --- |
| Voxel size | Table of Coulomb energy at the grain | Half the right value. The energy outside radius R is αħc/2R, so at R = d/2 it is αħc/d. The stated threshold, 2.8e-15 m, is right |
| Voxel size | A lock “at least 64,000 times smaller” | 64,360 is the electron’s length over the grain. The lock’s span ratio is 28,929. The figure is mislabelled, not false: with the 40 TeV line as well the lock is at least 1.1e7 times smaller |
| Rulings | “Packings with touching tetrahedra fill 74 per cent or all of space” | False. Pyrochlore fills 37.0 per cent and a tetrahedron-decorated diamond net 12.4 per cent. Both lock everywhere, so the note’s point survives |
| Charter, T6.5 | Grain limit 6e-18 m | Looser than the 1.6e-20 m in the note it cites. A grain of 1.5e-19 m passes the charter’s limit and fails the 40 TeV line |
| Kill tests | A grain below 4e-8 of the electron’s length passes | True for the existence lines only. The LEP speed lines need 3e-11 to 1e-12, and any mirror-symmetric nearest-neighbour net gives the quadratic term they test |
| Definitions | The half-energy radius is at least half the electron’s length | Not bounded. Two shells give a half-energy radius as small as wanted at the same spin |
| Definitions | A unit’s own rings sit at the knee, half a turn | They hold a third of a turn each, by the three-fold symmetry. Half a turn is reached only midway through a hop |
| Electrical review | Moment short by “at least 10^15” | 7.7e14 at the allowed grain, and 6.8e14 to 1.2e14 with the coupling included. Right as an order, not as “at least” |
| Ten spheres | “J above 6.8, where the bulk is in step too” | Holds only if U is below 41. U is a free number on the branch |
| Small clusters | Slip ratio 0.030 at J/U = 2 and 0.396 at J/U = 1 | The note says these are not converged, which is right. Converged values are 0.0207 and 0.370. Order ratios 0.720 and 0.532 converge to 0.752 and 0.543 |
| Small clusters | “Six to twelve times the coupling at which the bulk locks” | Uses a mean-field edge, J = U/6. A rough simulation puts the edge near J/U = 0.24, which gives four to eight |

Smaller slips, none of which changes a conclusion: 13 orders written for 12; 0.78227 for 0.782197; 3.5e17 called “cycles” where it is the frequency times the lifetime; 0.7822 called the stored energy where it is twice that.

## History of the frozen files and the saved scripts

Every frozen file was committed before its result and never edited afterwards, but that is all the record can show. Seven saved scripts do not run as saved, and three saved outputs have no script.

**What the commit history shows**

- There are 19 pairs of frozen file and result. Each frozen file was committed 8 to 156 minutes before its result.
- No frozen file was edited later. Every test is quoted word for word in its result, and no threshold was changed.
- 15 of the 19 results record at least a partial miss, a wrong figure or something unforeseen.
- The branch at the commit audited adds 63 files and changes none, all under `research/`. This was checked directly with git against the base commit, outside the item reports.

**What it cannot show**

- 16 results say the file was frozen “before anything was computed”. The record gives commit order only, on the session’s own clock. It can confirm frozen before the result, never frozen before computing.
- For the second attempt at derivation 1 the phrase is literally untrue. Geometry checks were run first, and both files say so.
- GitHub’s own push record could not be reached from the audit, so nobody has checked it.

**One headline contradicts its frozen rule.** The small-cluster result is headed “the earlier numbers stand”. By the letter of its frozen rule two tests failed, not one, and the rule then reads “not all stand”. Test R1 misses by 2.8e-9 against a tolerance of 1e-9 because the frozen figure was rounded. The note says “by the letter R1 misses” in its text, and no number changes.

**Saved scripts and outputs**

| Finding | Files | Effect |
| --- | --- | --- |
| Do not run as saved: a helper is missing | `ring_tests.py`, `ring_extra.py`, `ring_extra2.py`, `eom_check.py` | They need `br_dress.py`, which is saved in five sibling folders. `eom_check.py` and `ring_tests.py` ran for the audit once it was copied beside them; the second also needed its scratch paths repointed |
| Do not run as saved: paths point to a scratch folder | `cl_hub.py`, `d4r_tip.py`, `d4r_valid.py` | They ran for the audit with the path repointed and nothing else changed |
| Saved output with no saved script | `sp_b_extra3.json`, `sp_b_extra4.json`, `rs_table.json` | The figures tested were recomputed and agree |
| Scripts with no saved output | Derivations 1 and 2 | Derivation 1’s outputs were regenerated by the audit. Derivation 2’s were not run |
| Result names no script | 7 result notes | Scripts were found by folder |
| A listed batch is one case short | `batch4.txt` of the derivation 4 run lists 13 cases; a 14th is in `runs/` | None on the verdict |

Where a saved script ran, its output matched the saved output, most of them byte for byte, with three exceptions that change no verdict. One diagnostic in `angle_whole.json` (the pair ten apart) gives 60 turned contacts on rerun against a saved 53. `br_extra` differs in the sign of one tied pattern. `ring_tests` reproduces its verdicts and costs, with minor counts and tied patterns differing.

## How the audit was run

Each result was checked by a checker that had not seen the answer, and every fault it reported went to a second checker told to refute it. The audit read and reran only. Nothing on the branch or in the saved outputs was changed.

1. **Frozen file first.** The checker read only the file frozen before the result: the claim, the tests and the thresholds.
2. **Own code.** It wrote its own code or derivation from that file and recorded its own verdict on every test.
3. **Saved scripts.** It then copied the saved scripts, ran them unchanged, compared the output with the saved output and read the code for tests that cannot fail.
4. **Result note last.** Only then did it open the result note and give a verdict on each claim.
5. **Challenge.** Every reported fault of medium weight or more went to a second checker, whose brief was to refute it. Its verdict is recorded as upheld, partly upheld or refuted. None was refuted.

**What the two labels mean.** “Verified directly” means a checker’s own code or algebra gave the same figure. For the frozen tests of a result it was written before the checker saw the answer; some further checks were written after. “Inferred” means the claim was accepted by argument, by reading, or because the saved script reproduces its own saved output. Each report lists both. The checks of quotations, sources and numbers had no blind stage: they compare each statement with its source or recompute it.

**Limits of the audit**

- The checkers are the same kind of model that wrote the branch. They were kept blind to the answers, but an error that this kind of model makes consistently could pass both.
- Papers were read through a summarising tool that returns short passages. No paper was read in full, and arXiv could not be reached directly.
- The two results from time-stepped runs, the wave toy and the derivation 4 run, were each approved for one run. The audit replayed the saved cases and ran no new physical cases. Some were repeated at other step sizes, block sizes or round-off seeds.
- The branch was audited at commit `2c228c7`. Notes added after it were not read.

## What was not audited

Five frozen results, the earlier toys and everything added after the audited commit were not checked. They carry the same standing they had before the audit.

- **Frozen results not audited:** the second attempt at derivation 1, derivation 2, the paper part of derivation 4, ring signs other than rest, and the law for the big ratio.
- **Toys:** the (2,3) winding, the four-node hedgehog and the inertia toy. Only the wave toy was audited.
- **Plain notes:** their numbers and corpus quotations were checked. Their reasoning was not. This covers 20 of the 25 plain notes, among them the charter, the hardware note, the definitions page and the electrical review. The equations-of-motion note was audited in full. Four had their corpus quotations checked and nothing else: the flywheel note, the derivation-program note, the ruling site map, and the note on what derivations 1 to 4 require.
- **Standard results named from memory:** 76 of them, such as textbook formulas and constants, were not looked up.
- **Notes added after commit `2c228c7`,** including the electron’s object note of 23 December and the folder of working scripts.
- **The visual pages and the documents outside the branch.**
- **Whether the medium describes nature.** The audit asked whether each result follows from its stated model. It did not judge the model.

## Where each report is

Each item has its own folder under `independent-audit/` in the project’s files. `AUDIT.md` is the first checker’s report, `own_verdict.md` is the verdict it wrote before seeing the result, and `CHALLENGE.md` is the second checker’s attempt to refute the faults.

| Folder | Item |
| --- | --- |
| `cp-waves`, `cp-charge` | Two waves; the charge count |
| `lock-mass` | The lock and its mass |
| `whole-turns` | Whole turns and h |
| `sphere-angle` | One angle on each sphere |
| `spin-half` | Spin one-half |
| `sign-exclusion` | The sign that gives exclusion |
| `spin-on-sphere` | A spin on each sphere |
| `eom` | Equations of motion |
| `wave-toy` | Wave toy |
| `d1`, `d3`, `d4-run` | Derivations 1 and 3; the derivation 4 run |
| `cluster` | Small clusters |
| `backreact` | Back reaction |
| `ring-alone` | The ring that slips alone |
| `corpus-quotes`, `provenance` | Corpus quotations; history of the frozen files |
| `lit-survey`, `lit-bounds` | Surveyed papers; other papers and measured bounds |
| `num-dec21a`, `num-dec21b`, `num-dec22`, `num-scripts` | Numbers in the plain notes |

The checkers’ own code, logs and instructions are kept in one archive in the same folder, checkers-working-files.tar.gz, so the audit can itself be checked.
