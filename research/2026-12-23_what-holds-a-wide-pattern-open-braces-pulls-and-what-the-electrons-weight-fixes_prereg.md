# What holds a wide pattern open — the tests, fixed before any is worked

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A test note. Hypothesis
level. Nothing here is a ruling. Paper only: quadrature of fixed functions, least values
and roots of fixed functions, arithmetic, and the frequencies of fixed six-by-six
matrices at fixed wave vectors. No run, no engine, no edit to any existing file.

**Tags.** Kind: scaling bookkeeping (W1, W4), arithmetic against measured figures (W2,
W5, W6, W7), static frequencies of fixed matrices (W3). Where: the pattern's own width,
between one grain and the electron's own length. How fast: static, except W3 (long waves)
and W7 (a rate). How strong: W2 is the statement of how strong. Depends on our net: W3
only, which is worked on srs.

**Labels.** *Grant*: his words. *Carried*: taken from a finished note on this branch, in
the Sources list. *By head*: reasoned before this note was fixed and declared in section
5. *Standard*: textbook physics. *From memory*: not retrieved today. *Mine*: my choice
or reading, un-audited.

**How much of this is a test.** Six of the seven lines below can hardly fail: they are
bookkeeping or arithmetic whose answers were reasoned beforehand. They are fixed so that
the figures cannot drift afterwards. One line, W3, is a real test: its answer is not
known to me. The step's worth, if it has any, is the sorting in section 6 and not the
number of passes.

## 1. His words

- *Grant*, typed, 2026-12-23 18:50Z: "Proceed". It was his reply to a recommendation to
  take the step on which nets let the sizes vary first, "with the step on what holds a
  wide pattern open to follow it" (the recommendation's words). The first step is done
  (Sources 1). I read his word as covering this one too and told him so. It is a
  go-ahead for a paper step and nothing more.
- The step as it was put to him beforehand: "I list what could stop a wide pattern
  shrinking, check which our medium has, and say what the electron's weight would then
  fix in each."
- *Grant*, typed, 2026-12-22 13:54Z, on the finding that every lock on the branch is one
  grain wide while the electron is at least $7.7\times10^{14}$ grains wide (Sources 3):
  "That was my intuition as well, let’s keep pushing forward".
- *Grant*, spoken (machine-transcribed; may be misheard), 2026-12-23 01:18Z (Sources 9):
  "I think we can treat the electron as a calibration."
- *Grant*, typed, 2026-12-23 19:25Z, of a voxel: "The size should be determined by local
  reactance/stored energy and surrounding bulk medium/voxels right?" and "With a “ground
  state size”". Used in R1 (f) only.

## 2. What is already known on the branch

1. **A pattern held by slope energy alone shrinks** (*standard*, Derrick 1964; Sources 4
   and 5). The outside report listed three braces and said none is shown for this grid.
2. **An earlier step asked what could hold a pattern of the electron's size and found
   nothing** (*carried*, Sources 2): a field alone cannot rest; a law with no length
   needs a level eight to ten orders below what measurement allows; "the measured level
   has to be a rate, or come with one"; no second state. This step does not redo that.
   It asks the question the other way round: what kinds of term can hold a width at all,
   which of them the medium has, and what one measured weight fixes in each.
3. **Every lock built on the branch is one grain wide and a full-scale event**
   (*carried*, Sources 3).
4. **The medium** (*carried*, Sources 6): one angle on each contact of the srs net, the
   energy $\tfrac12\kappa\Phi^2$ on each ring of ten for a ring angle $\Phi$, light at
   $c^2 = 32\kappa d^2/\rho$, the quantum rule put in with $\hbar$ as an input, and
   $\kappa = \hbar c/(16\sqrt2\,\pi\alpha\,d)$. A ring is a straight-line spring up to
   half a turn and then slips. Half a turn is the medium's full scale.
5. **The electron's weight is a calibration** by his word above. So the question here is
   not what derives the weight. It is what one number of the medium the weight stands
   for.

## 3. The setting and the symbols

- $d$: the grain. Two cases: $5\times10^{-28}$ m, the largest the branch's bound allows,
  and the Planck length.
- $m$: the electron's weight. $\bar\lambda = \hbar/(mc) = 3.8616\times10^{-13}$ m, its
  own length.
- $R$: the width of a pattern. A wide pattern is one with $R$ far above $d$.
- A **brace** is a term of the energy that rises as the pattern narrows. A **pull** is a
  term that rises as it widens. A width is held where the two balance.
- A **kept action** is a wave whose energy over its rate is fixed. With the quantum
  rule, one quantum in a pattern of width $R$ has the energy $\xi\hbar c/R$, with $\xi$ a
  pure number set by the shape.

## 4. The tests, fixed now

- W1: "W1 the ledger of scaling (bookkeeping; can hardly fail): for the fixed shape f = exp(-r^2/(2 R^2)) in three dimensions, worked by quadrature at R = 1 and R = 2, the exponent n in 'goes as R^n' is +1 for the slope energy (the integral of |grad f|^2), +3 for an energy per volume (the integral of f^2), -1 for a fourth-power slope term (the integral of |grad f|^4), -1 for a second-slope term (the integral of (laplacian f)^2), -1 for the field energy of a kept charge spread as f with its total held fixed, -1 for the energy of a wave of kept action (the square root of the first integral over the second), and -3 for a kept count turning in phase (one over the integral of f^2); each within 1e-6 of the whole number"
- W2: "W2 a pattern of the electron's weight and width is a small signal (can hardly fail; the size of the figure is the point): with u_w = 3 m c^2/(4 pi lambda-bar^3), the mean energy density of one electron's weight spread through a ball of radius lambda-bar, and u_fs = n_r kappa pi^2/2, the energy density of the medium with every ring at half a turn, where n_r = 6/(8 sqrt2 d^3) rings per volume and kappa = hbar c/(16 sqrt2 pi alpha d), the amplitude A = sqrt(u_w/u_fs), as a share of half a turn, equals (8/pi) sqrt(alpha) (d/lambda-bar)^2 and is below 1e-20 at d = 5e-28 m"
- W3: "W3 the lattice's own correction (a real test; not worked beforehand): for light on the contact pattern on srs, with beta defined by omega^2 = c^2 k^2 (1 - beta (k d)^2) and c^2 = 32 kappa d^2/rho, beta is worked from the exact frequencies at k d = 0.02 and at k d = 0.01 in 21 directions (the cube axis, the face diagonal, the body diagonal, (2,1,0), (3,2,1) and 16 directions drawn with seed 11) for both waves; expected: beta is above zero in every direction for both waves (the lattice softens narrow patterns and braces nothing), the values at the two k agree within 5 per cent (so the correction is of fourth order in k and not third), and beta is below 100 (so that with either sign it could act only at a width of the order of ten grains or less)"
- W4: "W4 the balance (bookkeeping; can hardly fail): for E(R) = a/R + b R^q the least value, found numerically with a = b = 1, is at R* with R* E*/a = 1 + 1/q, that is 2, 1.5 and 1.3333 for q = 1, 2, 3, within 1e-8; and E(R) = sqrt((a/R)^2 + M^2) with a = M = 1 has no least value at a finite R (it falls at every R from 0.01 to 1e6); so with a kept action a = xi hbar c and the weight E* = m c^2 put in, the width is R* = (1 + 1/q) xi lambda-bar for every law of pull, and the weight fixes one number: a pull per length T = m^2 c^3/(4 xi hbar), or an energy per area b = 4 m^3 c^4/(27 xi^2 hbar^2) in b R^2, or an energy per volume B = 81 m^4 c^5/(1024 pi xi^3 hbar^3) in (4 pi/3) B R^3"
- W5: "W5 a kept charge as the brace fails on measured sharpness (can hardly fail): with the field energy of one charge outside the radius R, alpha hbar c/(2 R), as the brace, the widths are (1 + 1/q) alpha lambda-bar/2, that is 2.818, 2.113 and 1.879 femtometres for q = 1, 2, 3 within 0.001 femtometre; each is more than 1000 times a published upper limit on the electron's size, to be looked up after this note is fixed"
- W6: "W6 a ladder of kept action cannot hold the muon (arithmetic; can hardly fail): with rungs xi_n = n xi_1 under one pull the weights go as n^(q/(1+q)), so the measured 206.7682830 needs n = 206.7682830^((1+q)/q), about 42,753 for q = 1, 2,973 for q = 2, 1,223 for q = 3, and 207 for a wall at a fixed place; in every one of the four there are more than 200 whole numbers strictly between 1 and n, each a charged state lighter than the muon, and none is seen"
- W7: "W7 a second state must not be able to drop to the first by giving off light (can hardly fail): the natural rate for a charged pattern to drop through Delta = (m_mu - m_e) c^2 by giving off one photon is alpha Delta/hbar; a published upper limit on the share of muons that turn into an electron and a photon, times the muon's measured decay rate, both to be looked up after this note is fixed, is below 1e-20 of that rate"
- R1: "R1 reported, not tests: (a) the amplitude of W2 at the Planck length, and the grain at which it would reach one; (b) the share of the electron's weight that is in its own field outside its own length, alpha/2, and the weight of the same field taken in to one grain; (c) the three numbers of W4 in everyday units at xi = 1, the first also against c^4/(4 pi G) and against m c^2/lambda-bar; (d) the lowest roots for light in a ball whose wall reflects with minus one, as values of xi (the first root of d/dx[x j1(x)] and of j1(x)); (e) the rest rate m c^2/hbar as a share of the grain's rate c/d; (f) the same bookkeeping at one voxel: a kept action against the level c^4/(4 pi G) gives sqrt(4 pi xi) Planck lengths, carried from the core step, reach only"
- S1: "S1 headline: if W1, W2, W4, W5, W6 and W7 hold and W3 comes out as expected, the headline reads NOTHING IN THE MEDIUM AS IT STANDS HOLDS A WIDE PATTERN OPEN: AT THE ELECTRON'S WEIGHT AND WIDTH THE PATTERN IS A SMALL SIGNAL, SO ONLY A KEPT ACTION CAN BRACE IT, AND THE WEIGHT THEN FIXES ONE NUMBER OF THE MEDIUM AND PREDICTS NOTHING UNTIL A SECOND STATE IS NAMED; if W3 finds beta at or below zero in some direction, the first clause is replaced by THE LATTICE'S OWN CORRECTION BRACES IN SOME DIRECTIONS, BUT ONLY AT THE WIDTH OF A FEW GRAINS; any other failure is reported as it falls and the headline names the line that failed"

A line that fails is reported as it falls. No line is reworded after it is worked.

## 5. Worked by head before fixing (declared)

Everything in this section was reasoned before the note was fixed. Nothing in it was
computed by script, and no published figure was looked up for it.

1. **The exponents of W1** follow from counting powers of $R$: three from the volume,
   minus one for each slope taken, in each power of the field. A kept total charge
   spread over $R$ has field energy as one over $R$. A wave's rate goes as one over $R$,
   and so does its energy at kept action. A kept count $Q$ turning in phase has energy
   $Q^2/2I$ with $I$ going as the volume.
2. **W2.** $A^2 = (64\alpha/\pi^2)(d/\bar\lambda)^4$, so $A \approx 0.2175\,(d/\bar\lambda)^2
   \approx 3.6\times10^{-31}$ at $d = 5\times10^{-28}$ m. It reaches one only for a grain
   of about $0.47\,\bar\lambda$. Measured against the field of one charge at one grain
   instead, by head: about $10^{-28}$. The gap between the two is a power of $\alpha$.
   Either way the bends of the medium, which act at full scale, are smaller than the
   straight-line terms by the square of this.
3. **W3 is not known to me.** My expectation is the common case for a net with several
   spheres to a cell: the upper branches push the lowest one down, so $\beta$ is above
   zero. I have not derived it, and a net with rings of ten could differ by direction.
   The stored output of the wave step holds speeds at $kd$ = 0.001 and 0.002 from which
   the sign might be read. I have not opened it for this step.
4. **W4.** Setting the slope of $a/R + bR^q$ to zero gives $R^{*\,1+q} = a/(qb)$ and
   $E^* = (a/R^*)(1 + 1/q)$. The second slope is positive for every $q$ above zero. The
   root form $\sqrt{(a/R)^2 + M^2}$ falls for all $R$. The three numbers: about
   $0.053/\xi$ newtons; about $0.081/\xi^2$ joules per square metre; about
   $3.6\times10^{22}/\xi^3$ pascals. The corpus's 0.212 N, which is $mc^2/\bar\lambda$,
   is the first of these at $\xi = 1/4$. The corpus's energy density at its yield level,
   $mc^2/(8\pi\bar\lambda^3)$, is the third at $\xi$ near 0.86. Both are this bookkeeping
   read backwards: the weight goes in and comes out (*carried*, Sources 7). Neither is a
   test.
5. **W5.** $\alpha\bar\lambda$ is the classical radius, 2.818 fm. The branch has used
   "sharp below about $10^{-18}$ m" for the electron's charge before (*carried*, Sources
   3), so the factor of 1000 is known to be met.
6. **W6.** $206.768^2 \approx 42{,}753$; $206.768^{1.5} \approx 2{,}973$;
   $206.768^{4/3} \approx 1{,}223$. The last was found by the earlier step for a turning
   family (*carried*, Sources 2). That no charged particle lighter than the muon is known
   other than the electron is *from memory*.
7. **W7.** $\alpha\Delta/\hbar \approx 1.2\times10^{21}$ per second. From memory the
   published limit on the share is a few parts in $10^{13}$ and the muon's rate is
   $4.55\times10^{5}$ per second, so the ratio is near $10^{-28}$. This is the old
   argument against the muon as an excited electron (*from memory*).
8. **R1.** (b) $\alpha/2 = 0.36$ per cent outside; taken in to the grain the same field
   weighs about $(\alpha/2)(\bar\lambda/d) \approx 2.8\times10^{12}$ electrons, the
   branch's known figure with its own coefficient (*carried*, Sources 3). (d) from
   memory the roots are 2.744 and 4.493. (e) $d/\bar\lambda \approx 1.3\times10^{-15}$.
   (f) *carried*, Sources 8.

## 6. The sorting this step is for (*by head*, *mine*)

There are three kinds of answer to "what holds a wide pattern open", and they differ in
what the one measured weight stands for.

| Kind | What braces | What pulls | Needs | What the weight fixes | Where a second state would come from |
|---|---|---|---|---|---|
| A. A lump held by a bend | a term that grows faster than the square of the amplitude | the slope energy | the pattern at full scale | the level of the bend | a second lump, which must be barred from dropping to the first |
| B. A kept action in a hollow | the kept action, $\xi\hbar c/R$ | a wall, or a pull per length, area or volume | $\hbar$ as an input, and something for the wave to push against | the level of the pull | the next rung of the ladder |
| C. Nothing holds it | nothing | nothing | $\hbar$ as an input, and a rest rate for the wave | the rest rate $mc^2/\hbar$ | a second rest rate |

- **W2 decides against A** unless the grain is about half the electron's own length.
  That is the corpus's first picture, in which the grain is the electron's length and
  the electron is a full-scale event. His ruling that the grain is not that length moves
  the electron thirty places down in amplitude, and every bend of the medium with it.
- **W3 asks whether the lattice has a brace of its own** that is not a bend: a term in
  the fourth power of the slope but still the square of the amplitude.
- **W4 says what B fixes, W5 why a charge cannot be B's brace, W6 what B's ladder does to
  the muon.**
- **In C the width is not held.** A wave with a rest rate spreads freely. The electron's
  own length is then only the width below which pinning it down costs more than its
  weight (*standard*). Nothing has to hold it open, and the question becomes why the
  rest rate is $1.3\times10^{-15}$ of the grain's rate and not zero or one.
- **W7 applies to all three.**

## 7. Where the step leans on his open questions

- **Is $\hbar$ hardware?** Kinds B and C need it as an input. Without it a small-signal
  pattern has no brace at all: its amplitude, and so its weight, is free.
- **The electron's weight as a calibration** (his word). In each kind the weight goes in
  as one number, in keeping with it.
- **Has a voxel a size of its own, and his view of a ground-state size.** Not used,
  except that R1 (f) is the same bookkeeping at one voxel.
- **Are the spheres hard; may rows end.** Not used.

## 8. Limits

- A ledger of powers of $R$ for one fixed shape. A pattern may change its shape as it
  narrows, and a real proof minimises over shapes. Derrick's argument does that for the
  slope energy; the other rows are for the one shape.
- W2 compares mean energy densities. A pattern can be far above its mean at its centre.
  The charge's own field is: it reaches full scale at the grain, which is the branch's
  known difficulty and not a holder.
- W3 is the srs net and the contact pattern only.
- W5 to W7 use published limits read through a tool after fixing.
- Nothing moves in time. No statement is made that any of the three kinds exists in the
  medium.
- Mine, un-audited. Not a ruling.

## Sources

Sources 1:

- `research/2026-12-23_which-nets-let-the-spheres-sizes-vary-six-contacts-or-fewer-can-follow-one-over-distance-every-net-carries-an-even-gradient-and-light-still-bends-by-half_result.md`:79: "SIX CONTACTS OR FEWER LET THE SIZES FOLLOW ONE OVER DISTANCE WITH EVERY SPHERE TOUCHING"

Sources 2:

- `research/2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_result.md`:30: "**Rule S1: NOT FOUND.** No candidate has all four of: a finite energy, a size fixed by the"
- same file :245: "3. **So the measured level has to be a rate, or come with one.** A store that gives way"
- same file :251: "4. **No second state anywhere in the class.** The capped charge is unique. A turning"

Sources 3:

- `research/2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md`:20: "1. **The answer holds.** Every lock built on this branch is one grain wide, and it is a"
- same file :134: "with $\lambda = \hbar/m_ec$ (Weisskopf 1939). At $d = 5\times10^{-28}$ m that is 0.119: the"

Sources 4:

- `research/2026-12-21_boundary-backreaction-and-whole-turns_note.md`:134: "- *Standard.* Derrick's argument (1964): a field whose energy is only slope energy plus"

Sources 5:

- `research/2026-12-23_an-outside-report-on-equations-of-motion-compared-with-the-branch-where-it-agrees-what-it-adds-and-what-measurement-already-decides_note.md`:123: "b. **A wide pattern held by slope energy alone always shrinks.** *Report*, standard"

Sources 6:

- `research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`:184: "$$g^2 = \frac{\hbar}{\sqrt{\kappa\rho}} = 4\pi\alpha, \qquad \kappa = \frac{\hbar c}{16\sqrt2\,\pi\alpha\,d}"
- same file :171: "straight-line spring up to half a turn. There it meets the next whole number, and $j$"

Sources 7:

- `research/2026-12-23_flywheel-saturation-network-equations-and-mapping-to-known-physics_note.md`:32: "That is one relation between weight and size. It fixes neither."
- same file :39: "slowing sign (his ruling), and a level of energy density near $\hbar c/8\pi R^4$."

Sources 8:

- `research/2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md`:172: "$5.73\times10^{-35}\times\sqrt N$ m, which is $\sqrt{4\pi N}$ Planck lengths. Reach, not a test."

Sources 9:

- `research/2026-12-21_spherical-voxel-derivation-program_note.md`:556: "misheard): \"I think we can treat the electron as a calibration.\" On this branch the"
