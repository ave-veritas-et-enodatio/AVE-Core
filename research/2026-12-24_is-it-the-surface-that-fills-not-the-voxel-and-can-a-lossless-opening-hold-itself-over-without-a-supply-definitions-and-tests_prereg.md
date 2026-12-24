# Is it the surface that fills and not the voxel, and can a lossless opening hold itself over without a supply? Definitions and tests

**Date:** 2026-12-24, 02:53Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Seven lines fixed below; **none is worked at this commit.** Paper only: integrals,
static linear solves, least values of fixed functions and eigenvalues of fixed matrices. No engine, nothing stepped in time,
no file on `main` edited, no claim minted.

**Tags.** *Kind:* what one element of the medium does at its limit, and what holds it there. *Where:* one opening, the
openings of one cell, then a closed surface. *How fast:* at rest; the last line, a slow wave. *How strong:* full scale, one
grain. *Depends on our net:* worked on three nets (three, four and six openings to a cell), so the dependence is part of the
answer.
**Inputs, named as his ruling asks.** Planck's constant (it sets the full scale of an opening and the electron's length), the
fine-structure constant, the electron's weight, and the largest grain light allows, $d=5\times10^{-28}$ m. The law of an
opening near its limit is **put in** (section 3).
**Labels.** *Grant*: his words. *Corpus*: a quote with path and line. *Standard*: textbook, held from memory. *Mine*:
un-audited. *Bookkeeping*: could not have failed.

---

## 1. His words, and what is asked

*Grant*, typed, 2026-12-24 01:56Z, with a review of Volume 9 attached:

> "Review this as well, we’ve been saying when a voxel saturates or something to create a stable lock, but I think it’s
> actually the surface or the pores saturating, so only the boundary conditions and transfer energy, not the actual voxel
> itself. This markdown might be useful"

*Grant*, spoken, machine-transcribed, so words may be misheard:

- 02:44Z, on a list of the electron's behaviors offered to him (section 2): "I think that makes sense. And uh, give it a
  fundamental review yourself, and let's make sure we're categorized as for you. Which thing they belong to, the battery
  conditions of the voxel or the virtual magnetic bias. Or the both. We actually apply them." ("battery" is read as
  boundary.)
- 02:45Z: "Said aha. The gain. Or the base factor, right? Sure, to map this to select vector analogy, this would be the
  transient event. To the data, right?" (read as the transistor analogy: bias, gain, a transient that sets it.)
- 02:46Z: "Yeah, let's keep going with the transistor analogy. We have a small and large signal model for transistors. We
  also have the beta and the transconductance factor, right?"
- 02:47Z: "Are you sure it doesn't have a power supply? What's causing the constant expansion? And if expansion is
  constant, is that not unlike a constant voltage power supply?"

None is a ruling. Three questions follow. **(1)** Is it the opening that reaches its limit and not the cell? **(2)** Can a
lossless opening have two states it can rest in, and what holds it over? **(3)** What would a surface of such openings do to a
wave?

He was answered, unchecked, that a lossless medium cannot amplify, that the hold must come from stored energy as in a latch,
and that the fine-structure constant is a candidate for beta. This step checks that.

## 2. The electron's behaviors, sorted

The list he was offered and said makes sense: whole charge with Coulomb's field; a rest rate tied to inertia; spin one-half
with $g=2$; exclusion; looking pointlike when struck; stability; all with light left free.

*Boundary* here means a law of the contact or opening itself, or a count that sits on one sphere or cell. *Bias* means a steady
background pattern in the medium that is there before the electron is. "Virtual magnetic bias" is his phrase and he has not
defined it; the reading is mine. *Bulk* means the medium's own small-signal answer, with no background needed. Sorted by what
the branch has found, not by what might be:

| Behavior | Belongs to | Why, from the branch | Standing |
|---|---|---|---|
| Whole charge | boundary | the contact's number is an angle, so the count is whole, with Planck's constant put in | form found |
| Coulomb's field | bulk; no bias | Gauss's law on the net carries the count outward | form found |
| Light left free | bulk, and a condition on the bias | two waves at one speed; a background must be one light does not feel. A uniform circulation passes (section 9N of the single document) | holds |
| Rest rate | **bias** | half a turn through every ring, with a ripple on top; no wall takes part | form found on simple cubic and diamond, not on our net; the value is a dial |
| Inertia | **bias**, with the bulk's speed | follows from the rest rate if the charge's wave has light's speed, which is put in | form follows |
| Spin one-half, $g=2$ | **bias** | the wave of two parts, which the background makes | form found for the wave; on simple cubic and diamond both hands |
| Exclusion | boundary | a sign rule on a sphere's contacts, or a spin on each sphere | **put in by hand** |
| Pointlike when struck | boundary | the count sits on one sphere | form found for the count |
| Stability | boundary (the count) | a kept count with nothing lighter to pass it to; no wall has been needed | form found; what else could carry the count is not worked |

**What differs from the first sort he was given** (*mine*). That one put the rest rate, inertia and spin under both, and
stability on the filled surface. On the branch those three come from the background alone. So the hard ones share one missing
piece: **what in the medium sets the background.** His surface proposal would give the rest rate a second and different
source, a wall. Section 9E of the single document has what a wall costs: a size, and a ladder of overtones nobody has seen.
**A form should count only if the medium could have failed to give it**; by that rule the first row is bookkeeping once the
angle is put in.

The corpus has a bias of its own, the "Substrate DC Bias", and it is not this one. It sets the zero of the lengthwise
(dilatation) sector, where gravity's potential sits, and carries no circulation (Sources 3).

## 3. Definitions

**Opening.** The medium has two nets, the spheres with their contacts and the gap cells with the openings between them. An
opening is a closed ring of contacts: ten on our net, six on diamond, four on simple cubic. The net of cells is a net of the
same kind as the net of spheres on all three (*carried* for ours, section 9J of the single document; *standard* for the other
two), so a cell has as many openings as a sphere has contacts, $z=3$, 4, 6. His "surface" reads as the contacts on a sphere and
his "pores" as the openings of a cell. The working is done for the openings; it is the same arithmetic for the contacts when
the count sits on a sphere, except that there one unit of count need not be one whole turn of the element's law.

**Flow through an opening**, $f$: the sum of the contacts' angles round its ring. With whole turns $q$ kept in the cells, the
flows out of each cell add up to $2\pi q$. This is the state "one unit of count" of the lock step.

**Three laws from one kernel.** The corpus's kernel is $S=\sqrt{1-A^2}$ with $A$ the push over its level. It is used in three
ways (Sources 1):

- **(a) small-signal rise:** $dQ/dV=C_0/S$. The compliance at the working point rises as the push nears its level.
- **(b) whole-swing rise:** $Q=C_0V/S$, whose small-signal value is $C_0/S^3$.
- **(c) whole-swing fall:** $Q=C_0V\,S$, for the sideways dielectric, whose small-signal value passes zero at $A=1/\sqrt2$.

Laws (a) and (b) slow a wave under strain, which is his ruling of 2026-12-21. Law (c) speeds it. Here $Q$ is the flow $f$ and $V$
is the push that goes with it.

**Rest.** Everything in the medium but the opening in question. **The pure ratio** $\beta$: the opening's own small-signal
stiffness over the stiffness of the rest as felt at that opening. It is the loop inductance times critical current of a
superconducting ring with one weak link, in units of flux (*standard*).

**Held.** A state of least energy among all small changes of the flows with the counts kept: the least curvature over all flows
that add to nothing at every cell is above zero. **Over:** resting at a flow other than none, with no whole turn kept nearby.

**Blocks.** Cubes of the net that repeat. A single unit in a repeating block needs a spread-out background of the opposite
sign; the unit's strength is scaled so that its own openings carry exactly $2\pi/z$ each.

**Not in this step.** The contacts' inertia, any motion, the charge's hop, and the quantum rule except as the full scale.

## 4. Known or worked before this note was fixed

- The three laws' integrals, by head: (a) gives $V=V_s\sin(Q/Q_s)$, (b) gives a push that levels off, (c) caps the charge.
- $\beta=(z-2)/2$ by Foster's theorem for a net whose links are all alike. The two thresholds are textbook.
- The shares $2\pi/z$, by symmetry. On our net one third of a turn is on record from the lock step, with the straight law.
- For the unit on our net under law (a), a sum by head over a tree of cells gave a small positive curvature. So I lean to
  "held" there; on simple cubic I lean to "held" too; on diamond the openings have no stiffness of their own and I lean to
  "held" with less confidence. Pairs: no figure.
- The estimate for one layer of openings: half the power turned back at $S$ of order $10^{-15}$.
- The arithmetic on the universe's growth (section 6) is done and is no test.

## 5. The lines, fixed before any is worked

- Y1: "Law (a) integrates to push = level times sin(Q/Qs) with Qs = C0 times the level: the level is reached at the finite flow (pi/2) Qs, and S is the cosine of the flow, the small-signal stiffness over its value at rest. Law (b) integrates to push = level times x/sqrt(1+x^2) and never reaches its level. Law (c) can carry no more than half of Qs, reached at A = 1/sqrt(2). All to 1e-9 by quadrature"
- Y2: "One opening on law (a) with a rest that is linear: under a push from outside there are pushes with two held states exactly when beta exceeds 1; with no push a second held state exists exactly when beta exceeds sqrt(1+x^2) at the first root of tan x = x above pi, 4.6033. On law (b) there is one state at every beta and every push"
- Y3: "On a repeating block of N cells with every opening on the straight law, the resistance of the net across one opening is (2/z)(1 - 1/N) to 1e-9 on all three nets, so beta in the open net is (z-2)/2: 1/2 on ours, 1 on diamond, 2 on simple cubic. None reaches 4.6033, so on none of them does one opening stay over with no push while the rest is linear"
- Y4: "One whole turn kept in a cell puts 360/z degrees on each of its openings whatever the law: 120, 90 and 60. On law (a) the level is reached at 90 degrees, so one whole turn can bring at most four openings to their level, and it does so exactly for a cell of four"
- Y5: "With every opening of the block on law (a), the state with one whole turn kept in one cell is held on all three nets: the least curvature is above 0.02 of the straight law's on two sizes of block for each net"
- Y6: "With every opening on law (a), two opposite whole turns in neighbouring cells are not held on any of the three nets: the least-energy search started from them ends in the empty state"
- Y7: "A long wave on a line of cells with one element of small-signal stiffness S has reflection of size X/sqrt(1+X^2) with X = (w d/2v)(1/S - 1), to 1e-5 at w d/v = 1e-3 for S from 1e-3 to 1; so at the electron's rate and d = 5e-28 m half the power is turned back only for S at or below 6.5e-16, and openings at S = +1/2 or -1/2 turn back less than 1e-29 of the power"

**How much of it is a test.** Y1 to Y4 are identities or textbook and could hardly fail. Y5 and Y6 are open. Y7 is a formula
checked on a chain; its use at the electron's rate is arithmetic.

**Reported whatever comes out:** the energy of the unit under law (a) on each net, and its weight on ours; the least separation
at which a pair is held, on each net; how far past or short of its level any opening other than the unit's own stands.

**What each outcome would show.** Y5 holding: his idea is right in kind at one grain. What reaches its limit is the opening, and
what holds it there is a whole turn kept inside, with no supply. Y5 failing on a net: the filled opening gives way and the turn
escapes, so the filled state cannot be the hold there. Y6 failing: a whole turn can be made one step from its opposite, and the
kick that makes a pair could be a single opening going over.

**What it cannot show, whichever way it falls.** That this object is the electron. A whole turn kept in a gap cell was ruled out
as the electron's charge on 2026-12-22, because light would not be free (Sources 2), and one held at one grain weighs about
$5\times10^{12}$ electrons.

## 6. The growth of the universe as a supply (arithmetic, already done; no line)

His comparison is fair in form. An energy per volume that stays the same as volume is added is a supply at a fixed level: energy
delivered is the level times the volume added, as volts times charge. Checked figures, with the expansion rate and share from
memory: $5.3\times10^{-10}$ J/m$^3$ (3$H$ = $6.6\times10^{-18}$ a second), $3.4\times10^{-27}$ watts in each cubic metre,
$2.0\times10^{-64}$ watts in a cube of the electron's length. Against the electron's rest energy times its own rate,
$6.4\times10^{7}$ watts, that is $3\times10^{-72}$. The second figure is energy going round, not energy used; a lossless pattern
uses none.

**As a bias** (*by head*). A bias needs a level and no power, so the watts do not rule it out. What it is and how large it is do:

- Growth is the same in every direction, so it can push on an opening only through the net's hand. It does read differently
  forwards and backwards in time, which is the kind of thing the link with a phase asked for.
- Its size is the growth in one turn of the electron's phase: $2.8\times10^{-39}$. To hold one opening over with a push takes
  tens of degrees.
- For light it stretches the wavelength, which is measured, and gives no rest rate.
- Growth as a drive that sustains a pattern was worked on 2026-12-23 and closed (section 9A of the single document).

## 7. Not done here

What sets the background of section 2. The count on the spheres under the same laws, with its free number. Any motion of the
unit. A patch or shell of many openings beyond the arithmetic of Y4 and Y7. No run, no engine.

## 8. Sources

Sources 1, the three uses of one kernel and where the wall is put:

- `manuscript/backmatter/06_spice_verification_manual.tex`:296: "from 0 to 45~kV in 100~V steps, the derivative $dQ/dV$ yields"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:42: "since $Q = C_0 V/S(V)$, the AC-propagation capacitance is the $S^3$ form"
- `manuscript/ave-kb/vol4/falsification/ch12-falsifiable-predictions/dielectric-plateau-prediction.md`:30: "falls faster ($1-\tfrac32 A^2$ to leading order) and crosses zero at $E/E_{yield}=1/\sqrt2$"
- `manuscript/vol_9_vacuum_datasheet/chapters/03_pin_port_configuration.tex`:222: "at the topologically saturated core of any AVE-identified particle"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:35: "confinement cage"
- `manuscript/ave-kb/common/wall-taxonomy.md`:38: "There can still be a gradient toward the wall vs the wall itself"

Sources 2, carried from the branch:

- `research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md`:197: "The cell count is ruled out as the electron's charge."
- `research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md`:108: "| field on the unit's three rings | 0.33333 turn each"

Sources 3, the corpus's own bias:

- `manuscript/common_equations/eq_axiom_5.tex`:64: "that pins the bound (A1 dilatation) sector's absolute state"
