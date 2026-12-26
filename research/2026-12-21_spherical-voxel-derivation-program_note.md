# Spherical-voxel derivation program — ten derivations, in order

**Date:** 2026-12-21 · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** program record. No driver, no engine run, no KB or manuscript edit, no claim
minted, no status changed.

**What this is.** The list of derivations Grant approved on 2026-12-21 (18:17 UTC), in the
order he approved, with the format each one follows and a register of results. It sits under
the charter (`research/2026-12-21_spherical-voxel-program_CHARTER.md`), whose success criterion
is item 8 of this list.

**Labels.** *Grant*, *Answer given*, *Mine*, *Measured*, *Standard*: as in the other notes on
this branch.

---

## 1. Grant's words

- *Grant, typed, 18:16 UTC:* "What derivations should be attempted and documented?"
- He was given the list in §2, which ended: "Tell me if you'd like a different order."
- *Grant, typed, 18:17 UTC:* "Nope proceed as ordered"

**Reading (mine).** He approved the list and its order, to be attempted and documented. This
is not a GO to edit any file that exists on `main`, to open a pull request, to merge, or to run
the engine or any simulation. Those holds stand. Each derivation is a new note on this branch.

## 2. The list as it was given to him

> **First: the small-signal foundation.** These freeze the structure.
> 1. **Wave equation of the two-layer sphere medium.** Get c and the impedance from contact
>    stiffness and voxel inertia. Pass means exactly two sideways polarizations, no push-pull
>    light wave, and the same speed in every direction.
> 2. **The first bend of the curve.** From the contact geometry alone, find the sign and size
>    of the nonlinearity. Pass means waves slow under strain, and the two polarizations slow in
>    the ratio 7 to 4 with no input.
> 3. **Far field of a winding.** Show that a headed-arrow count gives a 1/r² field with
>    Coulomb's energy, and that it behaves like charge, not like spin, when time is reversed.
>
> **Second: the lock itself.**
> 4. **Existence of a turning lock.** Find a time-periodic, non-leaking solution, which the
>    static theorem doesn't forbid. Its energy sets the electron mass as a calibration.
> 5. **Inertia and contraction.** Show that a moving lock's inertia equals its trapped energy
>    over c², and that it contracts with speed by the right factor.
> 6. **Spin-½ and g = 2.** Get these from the phase-space sphere and the layer coupling, then
>    the α/2π correction.
>
> **Third: the targets.**
> 7. **Alpha as the layer ratio.** Either derive the ratio between the elastic layer's
>    impedance and the spin layer's, or show that it is only a relabelling.
> 8. **The muon.** Find a second large-signal state at 206.768. The same model must give the
>    tau, the lifetime falling as the fifth power of mass, and no decay to an electron plus
>    light. This is your success criterion.
> 9. **Gravity as common mode.** Light bending must come out at twice the Newtonian value, and
>    G must follow from the voxel count.
> 10. **Why only whole turns detach.** This is the origin of h, and it is the hardest. I'd
>     attempt it last.
>
> Derivations 1 to 3 need no runs, and nothing after them is meaningful until they pass.

## 3. Format of each derivation

One new note per derivation, with these parts in this order:

1. **Claim.** One sentence, with the pass test as approved in §2.
2. **Assumptions.** Every choice the result depends on. Where the structure is still open
   (pre-load and contact patch, the srs net against other packings, free or gripped twist,
   which layer carries light), the note either states the choice and why, or does both.
3. **Derivation.** Standard methods only, each step checkable.
4. **Kill test.** The measured fact the result is held against, with its number and source.
5. **Result.** Pass, fail or open, stated plainly. A failure is reported the same way as a
   pass.

**Freeze rule (charter T4, accepted by Grant "but let's evaluate each time we use the
limits").** The claim, the assumptions and the pass tests are committed to this branch
**before** the computation. The result is added in a later commit. If an assumption has to
change after the result is seen, that is a new attempt with its own frozen note, and the first
result stays on record.

**What counts as a run.** Linear algebra and arithmetic on a small matrix are paper work. The
engine, and any time-stepped simulation, need Grant's GO. Item 4 may reach that point. It will
be taken as far as paper allows and then put to him.

## 4. Measured facts each item is held against (mine)

| # | Held against | Source of the number |
|---|---|---|
| 1 | Two polarizations, no longitudinal light; speed the same in all directions to about $10^{-18}$; no dependence on colour; no dependence on handedness | hardware note §2, A3 to A5 |
| 2 | Light slows in a strained vacuum; the two polarizations in the ratio 7 to 4 (prediction of quantum electrodynamics; photon-photon scattering observed) | hardware note §2, A1 |
| 3 | Coulomb's law; charge does not change sign when time is reversed, spin does | standard |
| 4 | The electron does not radiate at rest and lives longer than $10^{28}$ years (from memory, to be retrieved) | to be retrieved at freeze |
| 5 | Inertia equals energy over $c^2$; contraction by $\sqrt{1 - v^2/c^2}$ | standard |
| 6 | Spin one-half; $g = 2(1 + \alpha/2\pi + \dots)$ | to be retrieved at freeze |
| 7 | $\alpha$ with no use of $e$ or $\alpha$ on the way in | this branch, two-layer note §5.3 |
| 8 | $m_\mu/m_e = 206.768$; the tau; lifetime as mass to the minus fifth; no decay to electron plus light | charter §2, §6 |
| 9 | Light bends by twice the Newtonian angle | to be retrieved at freeze |
| 10 | Acceptance facts W1 to W6 | `research/2026-12-21_boundary-backreaction-and-whole-turns_note.md` §4 |

## 5. Register

| # | Derivation | Frozen note | Result note | Outcome |
|---|---|---|---|---|
| 1 | Small-signal wave equation | `research/2026-12-21_derivation-01-small-signal-wave-equation_prereg.md` (frozen 2026-12-21, before computing) | `research/2026-12-21_derivation-01-small-signal-wave-equation_result.md` | **FAIL** (attempt 1). Centres free: always three waves. Near miss: rotation only on srs gives two sideways waves, the same in every direction, then fails on handedness, on any grip of twist or roll, and on needing the centres held |
| 2 | First nonlinearity: sign and 7 to 4 | `research/2026-12-21_derivation-02-first-nonlinearity_prereg.md` (frozen 2026-12-21, before computing; on the provisional medium, see the dated line below) | `research/2026-12-21_derivation-02-first-nonlinearity_result.md` | **Not passed.** Rolling contact: exactly linear, no bend. Marked points, full spring: a bend that depends on the absolute angle, not on strain. Marked points, slide only: no fourth-order cost for a uniform turn; left open |
| 3 | Far field of a winding | `research/2026-12-21_derivation-03-far-field-of-a-winding_prereg.md` (frozen 2026-12-21, before computing; on the provisional medium) | `research/2026-12-21_derivation-03-far-field-of-a-winding_result.md` | **FAIL.** A hedgehog of the turn field has no first-order strain and no fixed count. A centre of twist would be Coulomb's for an energy that depends on the curl alone, but it needs re-seated contacts, and the gear medium then cancels its field with its lengthwise turn. A whole turn of one sphere carries no flux |
| 4 | Turning lock | `research/2026-12-21_derivation-04-turning-lock_prereg.md` (frozen 2026-12-21, before computing; paper part only, on the provisional medium); run part `research/2026-12-21_derivation-04-turning-lock-run_prereg.md` (frozen before running) | `research/2026-12-21_derivation-04-turning-lock_result.md`; run part `research/2026-12-21_derivation-04-turning-lock-run_result.md` | **Paper part: open, needs a run.** Found on paper: an exact confined vibration on every ten-sphere ring, at $2c/d$ and $2\sqrt2\,c/d$; it rocks and does not turn, and its amplitude is free. A swinging sphere leaks; a sphere turning faster than the band top does not, at first order. **Run part: LOCK CANDIDATE STANDS by the letter of the frozen rule, not earned in my judgment.** A fast-turning sphere keeps its energy with every sphere free, but its axis tips over, quickly with the full spring and slowly with the slide-only spring; the two cases that passed were still upright at turn 300 only because they started exactly on axis. The ring vibration is lost at every amplitude run with marked points. No lock found on this medium |
| 5 | Inertia and contraction | | | |
| 6 | Spin one-half and $g$ | | | |
| 7 | α as the layer ratio | | preliminary corpus check only: `research/2026-12-21_two-layer-reading-and-alpha-as-layer-ratio_note.md` (relabelling as it stands) | not yet attempted |
| 8 | The muon | | | |
| 9 | Gravity as common mode | | | |
| 10 | Whole turns and $h$ | | | |

The register is updated by dated lines as results land.

**2026-12-21, derivation 1, attempt 1: FAIL.** Result in the note named in the register. A second
attempt changes a frozen assumption, which is Grant's choice; the candidates are listed in §11 of
the result note. Derivations 2 and 3 have not been started.

**2026-12-21, derivation 1, follow-up on nets that are not handed: FAIL on all three
arrangements.** Frozen in
`research/2026-12-21_derivation-01-attempt-2-non-handed-nets_prereg.md` before computing; result
in `research/2026-12-21_derivation-01-attempt-2-non-handed-nets_result.md`. It was the option
recommended to Grant after attempt 1, done while the choice was with him; he has not ruled on
it. The net without a hand (ths) loses the two-wave result. The mirror image of srs gives the
same two waves with the handedness reversed. Both hands in one cell give four waves. The
candidates for what comes next are in §7 of that result note. Derivations 2 and 3 have not been
started.

**2026-12-21, derivation 2 frozen on a provisional medium.** What to do after the two failures
of derivation 1 has been put to Grant; going on to derivations 2 and 3 with the single-handed
srs gear model as the provisional medium, its three failures carried as open debts, is the
option recommended to him. Derivation 2 was frozen on that option while the choice is with him.
If he chooses otherwise it stays as a side result.

**2026-12-21, derivation 2: not passed (two readings fail, one open).** Result in the note named
in the register. With centres held, a rolling contact is exactly linear and has no bend; marked
points with a full spring give a preferred orientation, not a strain response; marked points
with a slide-only spring are undecided at fourth order and would need their own frozen step.
The 7 comes from a term that mixes turning rate with strain; springs that soften alone give 3
to 1, which is the corpus's ratio. Derivation 3 has not been started.

**2026-12-21, derivation 3 frozen on the same provisional medium**, under the same standing as
derivation 2: the option recommended to Grant, started while the choice is with him.

**2026-12-21, Grant's choice on the medium.** On the choice put to him after the follow-up to
derivation 1, Grant chose the option "Go on to derivations 2 and 3": go on with the
single-handed srs gear model as a provisional medium that carries its three open debts.
Derivations 2 and 3 were frozen before he chose and now stand under that choice.

**2026-12-21, derivation 3: FAIL, and not rescued by letting a contact re-seat.** Result in the
note named in the register. Three things. First, the gear medium is exactly balanced (three
slide conditions per sphere, three turning freedoms), so away from zero wave vector and four
special planes it holds no locked-in strain; its lengthwise turn makes a lengthwise strain at
second order, $a = (d/2\sqrt2)(2\sum n_i^4 - 1)$, and cancels the field of any re-seated
contact. One of my frozen expectations (E3) was wrong on this. Second, a whole turn of one
sphere re-seats its three contacts together and leaves no field. Third, what would have to be
true: the lengthwise turn must cost exactly nothing at every wavelength, or be forbidden, and
a contact must re-seat by fixed steps. Derivation 4 has not been started.

**2026-12-21, derivation 4 frozen, paper part only.** Derivations 1 to 3 did not pass, and §2
said nothing after them is meaningful until they do. Derivation 4 is therefore limited to
whether the provisional medium can hold a lock at all: the medium's frequencies, one sphere
swinging or turning with its neighbours held, and the first-order condition for not leaking.
Whether a lock survives with every sphere free needs the full equations integrated in time,
which needs Grant's GO and is not part of this step.

**2026-12-21, derivation 4, paper part: open, needs a run; one exact confined vibration
found.** Result in the note named in the register. Eight of the medium's 24 frequency
branches are flat. They are vibrations of single ten-sphere rings, the net's shortest closed
loops, each sphere rocking about its outward contact; in the rolling reading they are exact
at any amplitude, confined and do not leak. They do not turn and their amplitude is free. My
frozen expectation E1 (no flat branch) was wrong. With marked points, a sphere turning faster
than the top of the band does not leak at first order, with a least energy of 12.5 to 26
$Ic^2/d^2$; whether it survives with every sphere free needs the full equations integrated
in time, which needs Grant's GO.

**2026-12-21, Grant's GO for one run, and the run frozen.** On the choice put to him after the
paper part of derivation 4, Grant chose "Run it once, off the engine": a standalone script of a
few hundred spheres, not the engine, with its pass tests frozen first. The frozen note is
`research/2026-12-21_derivation-04-turning-lock-run_prereg.md` (512 spheres, marked-point
springs, a turning sphere, a swinging control and the ring vibration). The GO covers that one
run. It is not a GO for the engine, for existing-file edits, a pull request or a merge.

**2026-12-21, derivation 4, result of the run.**
`research/2026-12-21_derivation-04-turning-lock-run_result.md`. The run was made once, as
frozen, on at most 512 spheres with a standalone script; the engine was not touched. By the
letter of the frozen rule the outcome is LOCK CANDIDATE STANDS: with the slide-only spring a
sphere started at 3 and at 6 $k_t d^2$ completed 300 turns, kept its energy and stayed on its
axis. The note says plainly why that label is not earned: the tip angle grows by a steady
factor in every turning case, from rounding error, and the 300 turns ended before it showed
(the fitted lines reach 0.1 rad near turns 360 and 1,300; not run). With the full spring the
sphere tipped over at every energy. What does stand: a sphere turning faster than about twice
the top of the band does not leak, to the accuracy of the run. The ring vibration failed at
every frozen amplitude, against my expectation; it is exact in the rolling reading only. One
validation (energy steadiness) missed its own mark by a factor of 1.9 and is reported there.
Checks added after the freeze are listed in the note's §1. For derivation 5: nothing found so
far on this medium can be set moving. A second run with changed assumptions would need
Grant's word again.

**2026-12-21, Grant's choice to take stock, and the discussion that followed.** On the choice
put to him after the run, Grant chose "Take stock on one page". The page is
`research/2026-12-21_what-derivations-1-to-4-require-of-the-medium_note.md`: what each of the
four results requires, sorted into what the bulk must do and what the pattern must do, as he
asked aloud; where the requirements meet and pull apart; and why the approved order cannot go
on to derivation 5 on this medium, which has no pattern that can move. It names three ways on
(a pattern at each contact as the variable; free centres; another net or both hands). Each
changes the medium and is his to choose. None has been started. The points he raised aloud
the same day, the answers he was given and my checks of them are in
`research/2026-12-21_spoken-discussion-after-the-turning-lock-run_note.md`. He asked for the
cosmology points among them to be noted for later; they are parked there.

**2026-12-21, Grant's choice of what to change in the medium.** On the choice put to him
after the stock-take, Grant chose "Pattern at each contact": on paper, the wave count and the
charge count again with one number per contact, starting from the corpus's own operators for
this net, frozen note first, no runs. This is a new attempt at derivations 1 and 3 on a
changed medium; the earlier results stand. Frozen part:
`research/2026-12-21_contact-pattern-medium-wave-and-charge-count_prereg.md`.

**2026-12-21, result on the changed medium.**
`research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`. Waves: PASS.
Exactly two waves at every wavelength and nothing else, sideways, one speed
$c = 4\sqrt2\,d\sqrt{\kappa/\rho}$ in every direction, no rest frequency, and no handedness
at any wavelength although the net has one hand. Charge: PASS ONLY WITH THE ANGLE. If the
number is an angle, each cell between spheres holds a whole number of turns that is kept,
has Coulomb's energy, keeps its sign under time reversal and leaves no line behind. Both
results rest on two assumptions of mine that are Grant's to rule on: no sphere has a
preferred zero for its pattern, and the number is an angle. Structure: the ten-rings close
into one cell per sphere and the cells form the mirror-image net; this resolves a surplus
the corpus recorded among its rings. One frozen expectation of mine was wrong. Open: the
bend, the lock, inertia, and above all the mass, since the field of one unit holds
$0.87\,\alpha\hbar c/d$.

**2026-12-21, Grant's choice of the next step.** On the choice put to him after that result,
Grant chose "The lock and its mass": on paper, one unit of count taken as the lock, its
energy, its stability and how it moves, with the two assumptions kept as provisional, frozen
note first, no runs. This is a new attempt at derivation 4, with the parts of derivation 5
that can be read off at rest. Frozen part:
`research/2026-12-21_contact-pattern-medium-lock-and-mass_prereg.md`.

**2026-12-22, result of the lock and its mass.**
`research/2026-12-21_contact-pattern-medium-lock-and-mass_result.md`: LOCK STANDS; NOT YET A
PARTICLE. One unit of count in one cell is a stable state with one energy,
$15.44\,\kappa = 0.869\,\alpha\hbar c/d$, and a Coulomb tail. It cannot pass to the next cell
without a step of $\pi^2\kappa/6$, 10.7 per cent of its energy. It weighs $4.9\times10^{12}$
electrons at the grain that the arrival times of light allow. It does not turn. It has no
motions of its own, so no heavier copy. With the ring energy as frozen the medium is exactly
linear below half a turn, so it has no bend. The medium is, in standard terms, compact
lattice electrodynamics, and the unit is that literature's lattice monopole; what would
follow from the standard quantum rule for an angle is recorded there as a hypothesis of
mine. The next step is Grant's to choose.

**2026-12-22, Grant's choice of the next step.** On the choice put to him after the lock
result, Grant chose "Whole turns and h, brought forward": on paper, the standard quantum
rule put on the angle, a test of which count can be the electron's charge and of whether it
can move, with item 10 taken before items 5 to 9, frozen note first, no runs. The quantum
rule goes in as an assumption with $\hbar$ as an input, so this is not a derivation of
$\hbar$, and item 10 in its own terms (why only whole turns detach) stays open. Frozen part:
`research/2026-12-22_contact-pattern-medium-whole-turns-and-h_prereg.md`.

**2026-12-22, result of whole turns and h.**
`research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md`: WHOLE AND TIED;
CELL COUNT RULED OUT, SPHERE COUNT ADMITTED; NOT YET THE ELECTRON'S CHARGE. With the quantum
rule on the contact number the count on a sphere is a whole multiple of $\hbar$ and is kept;
one unit of each count multiplied together is one full turn times $\hbar$, which is $h$, and
their strengths multiply to one quarter (Dirac's relation). With the cell count as the
charge each ring sum swings through 3.1 turns at rest and light gains a rest energy of
$380\,\hbar c/d$, so that reading is ruled out. With the sphere count as the charge the swing
is 0.046 of a turn and light is free; then $\alpha = \hbar/4\pi\sqrt{\kappa\rho}$, a
relabelling until something fixes $\sqrt{\kappa\rho}$. The sphere count is not yet the
electron's charge: it is kept at every sphere separately and so cannot move, one unit weighs
the same $0.869\,\alpha\hbar c/d$, and its sign under time reversal is that of an electric
charge only if the contact number itself reverses with time. The quantum of action was put
in, not derived; item 10 in its own terms stays open. The next step is Grant's to choose.

**2026-12-22, Grant's choice of the next step.** On the choice put to him after the result
on whole turns, Grant chose "One angle on each sphere": on paper, each sphere given one
angle of its own that can hand its count to a neighbour, then tests of motion, mass, top
speed and free light, frozen note first, no runs. The angle, its inertia and its coupling
are a new assumption of mine with two new constants, none of them derived. Frozen part:
`research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_prereg.md`.

**2026-12-22, result of one angle on each sphere.**
`research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md`: MOVES WITH
LIGHT FREE; NOT YET THE ELECTRON'S CHARGE. The sphere's own whole count is the charge and it
passes from sphere to sphere with its line of flux. With the angles in step light gets a
rest frequency $\sqrt{J/\rho}$ for every $J$ above zero (a superconductor; a boundary that
turns waves back with the sign reversed; a second length $c\sqrt{\rho/J}$). With the angles
spread light stays free, is slowed a little, and is slowed more in a strong field, which is
a bend with the sign Grant ruled, though its knee is still at the grain's full scale. Where
light is free the moving unit weighs more than the $0.869\,\alpha\hbar c/d$ of its field,
its inertia $\hbar^2/t d^2$ does not know its rest energy, and all its energies lie within
six hops, less than twice its rest energy. These are the marks of a moving charge one grain
wide; see `research/2026-12-22_grain-sized-locks-and-the-missing-second-length_note.md`. The
next step is Grant's to choose.

2026-12-22, later. Grant chose "Spin one-half, brought forward" (decision card, 14:01Z): on
paper, two places where this medium may carry half a unit of turning are to be tested, the
two counts together and the moving count's two-part waves, item 6 before items 5 and 8, with
the frozen note first and no runs. Before that step he asked two questions (14:08Z):
"Anything we should analyze scale wise? And what does the TKI tell us? Is that valid to use
here?" The check is in
`research/2026-12-22_topo-kinematic-isomorphism-and-scale_note.md`. In short: Axiom 2's
dictionary has no length of its own, so it cannot supply the missing second length; it puts
the electron and a grain-sized lock at one impedance and fifteen orders apart in level; its
one pure number, 10.9, is the one the whole-turns step found; and it holds on this medium
when the whole number on a contact is read as the slip and the angle as its partner, which
also gives the angle the reversal with time that the whole-turns step required. That reading
is mine and Grant's to rule on.

2026-12-22, later still. The frozen part of the spin step is
`research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_prereg.md`: the claim,
what "half a unit" can mean on a net with no continuous turns, the method, the pass tests
for the two counts together (P1, P2) and for the two-part waves (W1 to W4), the kill tests
(K1 to K3, E1 to E4), and what is expected, all committed before anything is computed.

2026-12-22, result of the spin step:
`research/2026-12-22_contact-pattern-medium-spin-one-half-two-places_result.md`. A HALF UNIT
IS FOUND IN BOTH PLACES; THE ELECTRON'S SPIN NOT YET IN EITHER. A sphere unit near a cell
unit has a twofold lowest level and levels in groups of 2, 4, 6, on all three blocks, as a
charge near a pole should; but the pair carries a whole pole, weighs at least
$29.8\,\hbar c/d$ and does not hold together. The moving unit's waves at the zone corner P are
two-part, of one speed and one hand, the net's two half-turns give them opposite signs in the
two orders, and their own circulating flow gives $g=2$; but they are not the charge's lowest
states, both crossings at a level have one hand, their speed is set by the hop, and nothing
excludes two units from one state. What has to be true is listed there with a published model
of the same kind of medium in which a sign in the ring term gives the charge exclusion (Levin
and Wen). Item 6 of the program stays open. The next step is Grant's to choose.

**2026-12-22, later.** Grant said aloud that a property given to the wave pattern may belong
to the centre of its energy or of its ring of stability, as with a centre of gravity or a
virtual neutral, and asked whether that would be a bulk property. The check is in
`research/2026-12-22_centre-of-energy-and-virtual-neutral_note.md`: the count already belongs
to a centre where nothing sits, and one unit's rest energy is all in the medium around its
seat, but that energy is within a few grains, so the idea does not by itself spread it. A
standard result gives the idea an edge: a pattern that carries the half unit as moving energy
is at least $\ell_{node}$ across, while the charge's seat is far narrower. He then asked, typed,
for the words to be made exact: what part of the electron is bulk and what part local, at
what lengths, times and frequencies, with the problem space and the solution space; which
framework to start from; the quantum rule walked and pictured; whether it is tied to
biquaternions, to the voxel's reactance or to stored energy; and what all of it means for the
derivations and simulations. That page is
`research/2026-12-22_electron-bulk-and-local-definitions-problem-and-solution-space_note.md`.
It proposes separate words for the four uses of "bulk", keeps the electron's three sizes
apart, tags every result on the branch (each is one grain wide, static or at the grain's
frequency, and at full strength), lists twelve unstated assumptions, and sets out two forks
that are his to rule on. He agreed, typed, to two ways of extending the work on paper: the
levels of one small cluster under the quantum rule, and published results for media of this
kind. Each is to have its frozen note first. No run stepped in time is approved.

**2026-12-22, later still.** Grant asked what happens when the spheres' angles in a ring
lock, and whether a phase transition or something like the Meissner effect follows; he then
typed: "Let's do what we can on paper, but give it an EE review first. How would this map to
electrodynamics as we know it, and what tools could be applied here". The review is
`research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md`. The paper work
on a ring of ten follows it, with its claim and pass tests committed first.

The same hour he put a candidate for the second fork of the definitions page: "Bulk back
reaction of the rest of the waves on the surfaces of the rest of the voxels?" It is checked,
with what it would have to pass, in
`research/2026-12-22_back-reaction-of-the-rest-as-origin-of-the-quantum-rule_note.md`.

**2026-12-22, the small clusters.** The first of the two ways was done: exact levels of a
ring of ten, a star of four and one cell, with the locking of a lone ring added. Frozen in
`research/2026-12-22_contact-pattern-medium-small-cluster-exact-levels_prereg.md`, result in
`research/2026-12-22_contact-pattern-medium-small-cluster-exact-levels_result.md`. The earlier
numbers stand. A lone ring of ten does not lock at the bulk's edge. One test failed: a ring
that is in step holds its windings from a coupling five times lower than expected. No item
of the ten is passed or failed by this; it is a check. The second way (published results)
is next.

**2026-12-22, the published record.** The second way starts with its questions fixed before
any search: `research/2026-12-22_published-results-for-media-of-this-kind_prereg.md`. Six
questions, three possible outcomes for each, and what I expect, written from memory. Reading
only.

**2026-12-22, ten spheres and the tetrahedron.** While the survey was being read Grant asked
seven questions in a burst, on the most compact ten spheres, a trapped sphere inside the
ring, whether equal spheres force ten, how a wave on a tetrahedron has the (2,3) relation, a
spinning tetrahedron as the electron, and whether the moment and the weight are back
reactions of a carrier wave. They are checked in
`research/2026-12-22_ten-spheres-trapped-sphere-tetrahedron-and-23_note.md`. One finding
bears on item 6: the net's repeating unit is the frame of a tetrahedron, and the paired waves
of the spin step are waves on it with a quarter turn of phase through each face. No item of
the ten is passed or failed by this. A paper test of the weight from back reaction is queued
after the survey, with its frozen note first.

**2026-12-22, the published record, result.** The survey is in
`research/2026-12-22_published-results-for-media-of-this-kind_result.md`. The record gives
one way to a light unit on a medium of this kind, closeness to its locking edge to 30
places, and one way to exclusion, a sign on the ring term, shown only on the cubic lattice.
No item of the ten is passed or failed by this. It bears on items 5, 6 and 8: the weight,
the spin and the heavier partner are each named by the record as not supplied.

**2026-12-22, the light's back reaction.** The test queued after the survey is frozen in
`research/2026-12-22_contact-pattern-medium-back-reaction-of-light-on-the-moving-unit_prereg.md`:
what the medium's own light adds to one moving unit's rest energy, inertia and width. It
bears on item 5. No assumption is changed.

**2026-12-22, the light's back reaction, result.** In
`research/2026-12-22_contact-pattern-medium-back-reaction-of-light-on-the-moving-unit_result.md`:
eight frozen tests hold and one fails. The medium's own light adds rest energy and inertia
of order $\alpha$ in the grain's units, leaves inertia unrelated to rest energy, and brings
no length other than the grain. The failed test is the one on width: a little over a tenth
of the added inertia comes from waves longer than ten grains, following a plain power of the
wavelength. Item 5 stays where it was: there is still no light, wide object to move.

**2026-12-22, the 377 Ω, and free against captured.** Three questions of Grant's are
answered as dated additions: §9 of
`research/2026-12-22_electrical-review-of-the-contact-pattern-medium_note.md` (the impedance
sits on the contacts and rings between the spheres; it and $\alpha$ are one measured number)
and §14 of
`research/2026-12-22_electron-bulk-and-local-definitions-problem-and-solution-space_note.md`
(free means transverse and at its own frequency; captured is everything else).

**2026-12-22, geometry, identification or coincidence.** In
`research/2026-12-22_impedance-ratios-geometry-identification-or-coincidence_note.md`: the
numbers in the impedance relations sorted by kind, the packing fraction against
$8\pi\alpha$ tested and left as a coincidence, and what a materials lens says the
fine-structure constant could be. It bears on item 7. For $\alpha$ to be geometry the
contact's stiffness and inertia could not be two separate constants.

**2026-12-22, the sign that gives exclusion.** Grant chose this step on a card (17:23Z). Its
frozen part is
`research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_prereg.md`. It
changes an assumption (a sign on the hop and on the ring term together) and bears on item 6.
Nothing from it is carried into the other notes unless he rules that the medium has the
sign.

**2026-12-22, the sign that gives exclusion, result.** In
`research/2026-12-22_contact-pattern-medium-the-sign-that-gives-exclusion_result.md`: all
eleven tests of the claim hold, and the two tests of whether exclusion is enough fail, as
expected. The sign can be laid on this net, costs nothing in symmetry or in light, and gives
exclusion. A lone unit's lowest state is still single and not two-part, a filled sea ends on
surfaces and not at the two-part points, and the weight and speed are untouched. Item 6 has
its first requirement met as a rule of hardware, not as a consequence; the other three
stand. Nothing is carried into the other notes unless Grant rules that the medium has the
sign.

**2026-12-22, ring signs other than rest.** Grant chose this step on a card (20:30Z). Its
frozen part is
`research/2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_prereg.md`. It keeps
the sign of the last step and lets chosen rings rest at half a turn, which is the same as a
fixed pattern of signs on the hops. It asks whether any such pattern leaves only two-part
waves at the top of a filled sea of units. It bears on item 6. A further changed assumption;
nothing from it is carried into the other notes unless he rules on it.

**2026-12-22, ring signs other than rest, result.** In
`research/2026-12-22_contact-pattern-medium-ring-signs-other-than-rest_result.md`: the claim
fails, as expected. Thirty-two patterns of six kinds were worked. In every one, every
filling of the sea but one half ends on a surface, and at one half the filled and empty
levels meet on a surface or on lines, never at isolated points. Item 6 stands where the
last step left it: exclusion has a known way to be met, and the two-part waves are still
not the low states.

**2026-12-22, a spin on each sphere.** Grant chose this step on a card (21:06Z). Its frozen
part is `research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_prereg.md`. It
changes the medium, in two readings that are both worked: a spin on every sphere as the
source of the sign, and two states carried by the unit and turned at each contact. It bears
on item 6. Nothing from it is carried into the other notes unless he rules on it.

**2026-12-22, a fixed background and a Machian boundary.** Grant asked (21:31Z) "Fixed, like
edge of universe, machian boundary?". The checked answer is
`research/2026-12-22_fixed-background-and-a-machian-boundary_note.md`: an edge cannot do it,
a closed whole demands a background without supplying one, and on this medium it would be a
whole number on every sphere. It bears on every sea test. No assumption is changed by it.

**2026-12-22, a spin on each sphere, result.**
`research/2026-12-22_contact-pattern-medium-a-spin-on-each-sphere_result.md`. A spin on each
sphere gives the sign rule exactly and adds only idle states. A two-state unit that turns at
each contact does not leave only points at the top of a filled sea: the nearest miss is at
half filling near a turning of 109.47 degrees, where isolated two-level points appear at two
opposite levels with two unequal speeds. Three steps on the sea have now failed. The weight
is untouched by all of them. Bears on item 6. Nothing is carried into the other notes.

**2026-12-22, what law gives the big ratio.** Grant chose this step by card (23:04Z). The
frozen note is `research/2026-12-22_what-law-gives-the-big-ratio_prereg.md`. It lists six
kinds of law that could put the electron's rest energy at $1.3\times10^{-15}$ of the grain's
level or below, states what each needs from the medium, and fixes sixteen tests before
anything is computed. A match of numbers is not a pass; a kind stands only if the medium as
it stands holds what the kind needs. Bears on items 5 and 8. It changes no assumption.

**2026-12-22, what law gives the big ratio, result.**
`research/2026-12-22_what-law-gives-the-big-ratio_result.md`. No kind of law on the list
can act in the medium as it stands. A leak through a barrier is the only kind whose reach
comes from the fine-structure constant alone: the exponent needed is 0.2501 of $1/\alpha$.
A ring of ten taken alone leaks at 2.35 times the ceiling, but inside the medium a ring
cannot slip alone, and the one slip that costs nothing joins no two states. Every kind also
needs a state of zero weight first, which the branch still lacks. A near miss is recorded
and logged in the charter's register as not met: the net's two shortest closed loops, 10 and
14, give 211.53 by the lone-ring formula against the muon's 206.768, while the tau misses by
a factor of 2.48. Bears on items 5 and 8. Nothing is carried into the other notes.

**2026-12-23, flywheel, saturation, network equations and mapping to known physics.** After
choosing the ring step by card (00:08Z) Grant typed eight questions (00:09Z to 00:24Z). The
checked answers are in
`research/2026-12-23_flywheel-saturation-network-equations-and-mapping-to-known-physics_note.md`.
In short: a flywheel of circulating energy with half a unit of spin has radius
$\ell_{node}/2$, which relates weight and size and fixes neither; saturation could hold a
size only with the slowing sign and at a level that is the electron's own scale, which
makes it an input and leaves the big ratio in the knee of a storage curve; the corpus's
nonlinear wave equation has the speeding sign, holds no pattern by the corpus's own tests
and contains no length; the bulk of this branch's medium maps to known physics exactly and
the pattern does not yet. He asked whether a note with every equation of motion and every
input should come before the ring step and was advised yes; it is written next, and the
ring step follows with the flywheel reading added to its list. Bears on items 5, 8 and 9.
It changes no assumption.

**2026-12-23, the equations of motion in one place, every input, and names.**
`research/2026-12-23_equations-of-motion-inputs-and-map-to-known-physics_note.md`. The
medium of this branch is written out in four layers with the equations each obeys: the bulk
(Maxwell's equations exactly at long wavelength), whole turns with the quantum rule
(compact electrodynamics on a lattice), one angle on each sphere (an array of
superconducting islands with its own light), and the options tested for exclusion and spin.
Every input is listed. The grain stands where quantum electrodynamics has the electron's
weight, so the weight must come out as a pure number of $1.3\times10^{-15}$ or less. Eight
things separate the last layer from the electron's own equation. Grant asked aloud whether
the naming is right: the word saturation has stood for four things in these notes, two of
them opposite, and §9 proposes a rule (a store that fills, a store that gives way, a bend
that levels off). The ring step he chose by card follows. It changes no assumption.

**2026-12-23, a ring that can slip alone.** Grant chose this step by card (00:08Z). The
frozen note is `research/2026-12-23_a-ring-that-can-slip-alone_prereg.md`. It fixes a list
of cuts and additions at one ring of ten, and for each asks four things: is the ring's slip
free, does it join two different states of equal energy, are those two hands at one place,
and what is the exponent of the leak. The flywheel reading of his question of the same
night is on the list as a ring biased at half a turn. Reach is reported as a word and is
never a pass. Bears on items 5, 6 and 8. It changes the medium, and nothing from it is
carried into the other notes unless he rules.

**2026-12-23, a ring that can slip alone: result.** Worked as frozen, in
`research/2026-12-23_a-ring-that-can-slip-alone_result.md`. All eleven tests hold. No cut on
the list gives two states: a ring is freed only when every other ring through one of its
contacts is dead, or all fifty neighbours are, and then its slip joins a state to itself. A
hole of one contact or one sphere frees nothing. A ring biased at half a turn, which is the
flywheel reading, gives two different states of equal energy joined by its own slip, in
form. It fails in size three ways: the exponent of the leak is 6.6 to 6.9 where 34.3 is
needed, each state stands 6.4 $\hbar c/d$ above the medium at rest, and nothing in the
medium supplies the half turn. Nothing in the family lands in the band round the needed
exponent. Three figures I had written in advance were wrong and are set out in the note.
Bears on items 5, 6 and 8: the leak route at one ring of this medium is not there without
hardware put in by hand. Nothing from it is carried into the other notes unless he rules.

**2026-12-23, stock-take after ten steps.** At Grant's card choice ("Take stock on one
page", 01:10Z), in
`research/2026-12-23_stock-take-after-ten-steps-on-the-contact-pattern-medium_note.md`.
Nothing computed. The ten paper steps on the contact-pattern medium are set in one table.
Each closed a different way of bridging one gap: the medium has one length, and what it
holds weighs at the grain's own level, where the electron is at most $1.3\times10^{-15}$
of it. The routes left to the electron's weight are a leak in two untested forms, the
electron's size put in as a characterised level, and his cage round a trapped sphere. The
first ruling asked of him is whether the weight is to be derived or characterised. Items
5, 6 and 8 wait on that.

**2026-12-23, the electron's weight as a measured level.** Grant chose by card (01:18Z)
"Put it in as a measured level". Spoken the same minute (machine-transcribed; may be
misheard): "I think we can treat the electron as a calibration." On this branch the
electron's weight is now an input. The program's number, 206.768, becomes a ratio of two
states of one object at the electron's scale. The frozen test for the step that follows is
`research/2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_prereg.md`, committed
before any of its tests was run; what was worked beforehand is declared in its §6. It asks what could hold a pattern of that
size where the stores give way at one measured level, by exact identities only, and it
reopens on paper the route the corpus closed on 2026-07-08. Items 5, 6 and 8 of the
program wait on its outcome.

**2026-12-23, where the 43.65 kV level comes from, and the vacuum data sheet.** Two
questions he asked aloud while the frozen test was being written are answered in
`research/2026-12-23_where-the-43-kv-level-comes-from-and-what-the-vacuum-data-sheet-gives_note.md`.
The level is stated in the corpus and not derived, and this branch had leaned on it in a
way the corpus does not. The data sheet's own reading of its $C_0/S$ law (charge over
voltage, level 511 kV) went into the frozen test before it was committed.

**2026-12-23, what could hold a pattern of the electron's size: result.** Worked as frozen,
in `research/2026-12-23_what-could-hold-a-pattern-of-the-electrons-size_result.md`. Rule
S1: NOT FOUND. Ten of eleven tests hold. A field cannot hold itself at rest. A store that
fills cannot hold a pattern in motion, and a store that gives way is not forbidden, so his
sign of 12-21 is the one that could hold. But a law with no length in it needs its level
between about 0.3 and 90 Schwinger fields to make something weighing one electron, and the
published limit on such a law, from light scattering off light at several GeV, is above
$10^{10}$. Nothing in the class has a second state. My reading is that the measured level
has to be a rate, or come with one; that is his to rule. Items 5, 6 and 8 of the program
still have nothing to stand on.

**2026-12-23, the working scripts and saved outputs are on the branch.** On Grant's word
(typed, 01:23Z: "Go"), the scripts behind the notes above and the outputs they saved are
added as new files in `research/2026-12-23_spherical-voxel-working-scripts/`, with an
index, `research/2026-12-23_spherical-voxel-working-scripts/INDEX.md`, that matches each
file to its note. They are as-run records: nothing was run again and no script was
changed. From here on each step's script and output are committed with its notes.

**2026-12-23, three questions: coupling between rings, toroids, the short circuit.** Checked
in `research/2026-12-23_coupling-between-rings-toroids-and-the-short-circuit_note.md`. A
coupling between rings at the grain is not the missing piece: it is handed, or a rescaling,
or a reach of about a grain. The net has a toroid's form (the ten rings round one contact)
and, as written, gives it no substance. The −1 has to be what the pattern's own wave sees.
A caveat on handedness is added to the wave result. Grant then wrote (02:45Z) "Yes we need
to understand the fundamentals first": the next paper step defines the electron's object.

**2026-12-23, the electron's object defined.** Definition and tests in
`research/2026-12-23_the-electrons-object-defined-from-first-principles_prereg.md`, result in
`research/2026-12-23_the-electrons-object-defined-from-first-principles_result.md`. Verdict by
the rule fixed beforehand: a count without a hold. A (2,3) is not forced; it is the first
knotted pair whose frames return reversed once round the chain. Seven spheres are the
fewest that can carry it and ten on the net. A closed chain of touching spheres locks the
sphere inside it only from seven up, so Grant's two candidates meet at seven round one.
Neither simple law for neighbours holds the pattern there, no other pair on the same ring
weighs more than 2.5 times it, and the object is a few grains wide. Nothing is added to the
attempt register: no figure near the criterion was produced.

**2026-12-23, a working rule, and the next step.** Grant wrote (03:12Z): "we are attached to
the search, not the present object/net". Recorded, with how it is applied, in
`research/2026-12-23_working-rule-attached-to-the-search-not-the-present-object-or-net_note.md`:
from here each note says whether its result depends on our net. He then chose by card
(03:13Z) "Test the cage of seven round one"; the test is in
`research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_prereg.md`,
committed before it is worked.

**2026-12-23, the cage of seven round one.** Result in
`research/2026-12-23_the-cage-of-seven-round-one-does-the-trapped-sphere-hold-a-23_result.md`.
With one law of agreement on all fourteen contacts, the trapped sphere does not hold a
(2,3): it cannot feel the evenly spaced pattern, pushes it off, and ties all eight frames to
one. The bare chain of seven holds one whole turn; with the eighth sphere in, that is gone
too. One of my tests fails as worded, so by the letter the rule reads held in one case; that
is not earned, and the note says why. The law of rolling contact was not used and is the
open question for this candidate. Nothing is added to the attempt register.

**2026-12-23, the cage with rolling contact.** Grant chose by card (11:41Z) "Same cage, with
rolling contact". The test is in
`research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_prereg.md`,
committed before it is worked: the first medium's no-slide rule on every contact of seven
and of eight round one, and an exact count of what can still turn.

**2026-12-23, the cage with rolling contact, result.** In
`research/2026-12-23_the-cage-with-rolling-contact-what-can-still-turn-seven-against-eight_result.md`.
With the first medium's no-slide rule on every contact, no sphere of seven round one can
turn, and eight round one keeps exactly one motion. The trapped sphere is what locks: a
bare chain of seven has seven free motions. The lock goes by odd and even, survives with
the centres free, and is not special to seven: six round one in two triangles locks with
one sphere fewer. It holds any pattern, chooses none and gives it no energy, so it is a
hold without a weight, where the law of agreement gave a weight without a hold. The srs
net has only even closed chains and cannot show it. Nothing is added to the attempt
register: no figure was aimed at.

**2026-12-23, Volume 9 on transducers, memristors, ports and network equations, a review.**
In
`research/2026-12-23_volume-9-on-transducers-memristors-ports-and-network-equations-a-review_note.md`.
Asked for before the next paper step. Volume 9's transducer is a dictionary between
lengths and charges, ratified as exact at long wavelength and as not a mechanism. Its
memristor is a lag that forgets within $10^{-21}$ s; what the corpus has for "before and
after" is its ratified split between what persists, which is lossless, and what crosses,
which carries the arrow. Its ports are four a node in the text and three on the srs net,
and its electron is one port open to light and two closed. The network equations are
printed as forms; by Volume 9's own lines they do not yet close on an electron. The review
poses the next step: the crossing is one contact re-seating by one step, and what persists
is the strain the lock then keeps. Nothing is added to the attempt register: no figure was
aimed at.

**2026-12-23, what a locked cage can store, the test.** In
`research/2026-12-23_what-a-locked-cage-can-store-a-contact-that-re-seats-and-what-is-kept_prereg.md`,
committed before its tests were run. Each rolling contact becomes a spring between two
seats; a contact may let go and take hold again a step away; what is asked is which
strain patterns the cage then keeps, alone and with its centres held, and whether a single
step stays where it is put. The length of the step is assumed and is a new length. Most of
the answer follows by head from the counts of the rolling-contact result and is declared.

**2026-12-23, what a locked cage can store, result.** In
`research/2026-12-23_what-a-locked-cage-can-store-a-contact-that-re-seats-and-what-is-kept_result.md`.
A chain of seven round one, locked by rolling contact, keeps no strain by itself: it has
exactly as many conditions as freedoms, so whatever contact re-seats, the spheres take it
up. With its centres held it keeps four states, and each presses on whatever holds it, so
what is kept is kept jointly with the surroundings. A single step stays where it is put.
Eight round one keeps one state alone, a mismatch wound into a ring of gears, and it is
the cage that is not locked. A cage stores alone only with more touches than a chain
round one has, or with its twist gripped. The energies are fractions of the energy of one
step, they vary continuously, and the step is a new length that is not derived. Nothing
is added to the attempt register: no figure was aimed at.

**2026-12-23, roll and agree together on the cage, the test.** In
`research/2026-12-23_roll-and-agree-together-on-the-cage-is-a-wound-pattern-kept-and-what-does-it-weigh_prereg.md`,
committed before its tests were run. The frame law of agreement and the rolling rule are
put on the same cage, the frame being the sphere's own orientation. Under exact rolling
the cage of seven cannot turn, so every pattern is kept and the bare question is trivial;
what is asked is which wound patterns are kept with no force in any contact, what they
weigh, and how stiff rolling must be to hold them where agreement alone lets them go. A
family of such patterns is constructed by head and declared.

**2026-12-23, a trapped wave on the inner voxel's surface, defined.** In
`research/2026-12-23_a-trapped-wave-on-the-inner-voxels-surface-the-object-defined-before-any-test_prereg.md`.
Asked for by Grant in typed words, to be defined before it is tested. The object is a
wave on the surface of the trapped sphere of a locked cage, the contacts being points
that the rolling rule holds still. Two readings are kept: the surface shearing within
itself, of which the rigid turning used so far is the lowest pattern, and one number at
each point. The first tests are counts of the patterns the cage does not touch. At his
spoken word the note also carries the balance of the wave's outward push against the
bulk's, the absolute value as the calibration, and the test a moving pattern must pass.
Nothing is computed in the note. It declares what the object does not supply: a scale
beyond the calibration, a contact size, what the bulk pushes with, a large ratio between
low patterns, a way to move, and a charge.
A dated section added the same day, before any test was worked, sets out what each
kind of wave on the surface predicts (twisting; squeezing mixed with in-and-out; one
number at each point) and fixes three more tests, so that the kind is chosen by test and
not beforehand.

**2026-12-23, a trapped wave on the inner voxel's surface, result.** In
`research/2026-12-23_a-trapped-wave-on-the-inner-voxels-surface-what-the-cage-picks-and-what-it-does-not_result.md`.
Verdict by the rule fixed beforehand: THE CAGE PICKS A WHOLE NUMBER AND NO SCALE, AND THE
CAGE ALONE DOES NOT PUSH BACK. The cage sets the lowest level at which each kind of wave
has patterns it does not touch, and nothing else. Seven round one alone gives way to a
swelling of the trapped sphere with no force; eight round one resists it. Neighbouring
patterns weigh nearly alike. One count fails by its letter in one arrangement of 201 and
the cause is given. The test of a moving pattern is not yet applicable.

**2026-12-23, record check.** Asked by Grant in spoken words (machine-transcribed; may be
misheard): "Fair enough. Let's also make sure we've been documenting appropriately."
Checked by searching the notes of this branch for his words of the day. Recorded, with
the checks of what he was answered: the review of Volume 9 (transducers, memristors,
ports, network equations; his "before and after" and the stability criterion); what a
locked cage can store; the choice of rolling and agreement together, whose test is fixed
and **not yet worked**; the trapped wave on the inner voxel, its balance of pushes, the
calibration, the moving-pattern test, the kinds of entrained wave, his question on
inductance and capacitance, and his questions on the whole surface, the reflection of
$-1$ and exclusion (the last three in the result named above). Two spoken remarks of the
day were not on the branch until this line: "The electron is effectively um, forever
lasting as far as the time frame or horizon of the universe, observable universe goes.
And I think we can't necessarily say what's happening on the inside if we can't see it.
So really, it's only the boundary conditions we should be focusing on, right?" and "Now,
well, that turns stepping back, looking at this from just fundamental first principles
of hardware, electrical engineering. What are we missing and what makes most sense to
you here?" The first is a view of his that bears on the trapped wave: an untouched
pattern on the inner sphere is, in the small-signal model, exactly a thing that cannot
be seen from outside. The second led to the wider reading of Volume 9. Neither is a
ruling.

**2026-12-23, roll and agree together, result.** In
`research/2026-12-23_roll-and-agree-together-on-the-cage-kept-by-rolling-weighed-by-agreement-and-nothing-picked_result.md`.
Verdict by the rule fixed beforehand: KEPT BY ROLLING, WEIGHED BY AGREEMENT, WHICH
AGREEMENT ALONE LETS GO. A pattern on the cage of seven can have both a hold and a
weight when the two rules act together. The hold does not choose: every pattern is kept
under exact rolling, the no-load patterns form a long list with continuous families, and
their weights lie within a factor of five. This closes the record gap named in the
record check above.

**2026-12-23, a framing in Grant's words (spoken; not a ruling).** Spoken,
machine-transcribed, may be misheard:

- 15:16Z: "Additionally, one framing concept I want to try to put out there is that what
  we're doing is essentially creating a material where the voxels themselves are the
  actual building blocks, and the lattice or connections and nodes around each voxel is
  really a virtual lattice created from an exclusionary zone. Or a zone of non-influence
  to the local voxel, right? And that zone or that virtual lattice or that interstitial
  space is where electromagnetic radiation propagates at."
  (Added 2026-12-23 after 18:20Z: he has since corrected this in typed words. Light rides
  the surfaces of the voxels, not the space between. See the paragraph "2026-12-23, light
  rides the surfaces" at the end of this log.)
- 15:17Z: "Another way to say this is that the shadow, the voxels, is our virtual is our
  reality. But the shadow of our reality is the voxel or the material." He was given this
  reading to confirm: everything we observe lives in the space between the voxels, so our
  reality is the shadow the material casts, and the material is the part never seen
  directly. 15:18Z: "I think so." A tentative yes to that reading.
- 15:18Z: "I'd imagine what sets the size is the saturation point for the stored energy,
  both the interior and exterior wave of each voxel, right? And so we're going to end up
  finding probably eigenmodes or eigenvalues here. We're going to have to think through
  -3 dB points regions of influence and how we can actually properly model this. But I
  think this helps us frame our material properties questions and pursuits around this
  material."

He was answered, with the warning that it was unchecked: that the framing fits the
branch's medium, where light lives on the contacts and rings between spheres; that it
makes the lattice the shape of each voxel's zone, so its geometry should follow from
packing and not be chosen; that it must say what sets the zone's size and why light in
the gaps sees no grain and no handedness; that the size becomes an eigenvalue problem
with a half-power radius as the region of influence; and that a store which fills needs a
bend that the branch's medium does not have below half a turn.

Checked against the branch (*mine*):

- **Fits, with one precision.** In the changed medium of 12-21 the numbers that carry
  light sit on the contacts, which are where spheres touch and not empty space. Their
  second count sits in the cells, which are the gaps, and the net of gaps is the same net
  of the other hand threaded through the net of spheres (the wave-and-charge-count
  result). So half of light's bookkeeping is in the gaps and half on the touching points.
  Also consistent: the first derivation, in which light as a wave of the spheres' own
  turning failed.
- **Not derived here.** On this branch the net was put in and not got from packing. His
  framing asks for it to follow from how voxels keep each other out. No step has tried
  that.
- **A size from a level** (*standard*). A problem of eigenmodes that is linear fixes
  rates and shapes and never a size or a level. A size comes only from a bend, a store
  that fills, or from an amount that is kept. The trapped-wave step of this morning used
  the second, the amount of wave kept and balanced against the bulk, and left the size to
  calibration. His remark names the first. Both stay open.
- The answer's "linear below half a turn" is right for the rolling rule, which is exactly
  linear, and not for the agreement law, which is a cosine and levels off at a half turn.
- A half-power radius needs a reference level. Where an outside field dies off
  exponentially its decay length is the natural measure; where it falls as a power of the
  distance there is none. To be fixed when a model is written.
- **A question his framing raises** against his ruling of 12-21 that the electron is a
  "Pattern, which can only exists on surfaces of voxels". A surface is the border between
  a voxel and its gap. On which side does the electron's pattern count, the material or
  what is observed? His to say.

His question of 15:13Z, on why a (2,3) could be required for a lock, is recorded with its
check in section 8 of
`research/2026-12-23_what-picks-one-pattern-on-the-cage-whole-turns-the-sign-and-other-candidate-rules_prereg.md`.

**2026-12-23, what picks one pattern, result.** In
`research/2026-12-23_what-picks-one-pattern-on-the-cage-the-sign-and-least-weight-pick-one-on-an-incomplete-list_result.md`.
Verdict by the rule fixed beforehand: THE SIGN AND LEAST WEIGHT PICK ONE, ON AN
INCOMPLETE LIST; WITHOUT THE SIGN THE LIGHTEST IS ONE SPHERE TURNED HALF ROUND. Whole
turns of a frame count only as odd or even, so "whole turns" and "the sign" are one rule
on the cage, and it leaves eighteen separate patterns. The lightest of them is lopsided
and is not a wound pattern. The search is shown to miss patterns that exist. The next
step is the one Grant named the same hour: which packing and contact stiffness give the
bulk twice the shear, as the top priority, in his words "So we don't have a chosen
lattice, we have a derived lattice from observed material properties."

**2026-12-23, which packing gives the bulk twice the shear, result.** Grant named this
step himself and made it the top priority (typed, 15:22Z and 15:27Z): "So we don't have a
chosen lattice, we have a derived lattice from observed material properties." Test note
`research/2026-12-23_which-packing-gives-bulk-twice-shear-the-moduli-of-touching-spheres-on-five-nets_prereg.md`
(committed before its tests were worked), result
`research/2026-12-23_which-packing-gives-bulk-twice-shear-not-by-packing-fraction-and-on-none-of-five-nets-while-direction-free_result.md`.
No packing fraction does it: wherever spheres move with the average strain the ratio
depends only on how stiffly a contact resists sliding compared with pushing, and its
greatest value is 5/3, below the corpus's 2. On the face-centred, body-centred, simple
cubic, diamond and srs nets no stiffnesses give the bulk twice the shear while the net is
the same in every direction; evenness in direction forces Poisson's ratio to zero or
below. What the ratio does say is that the medium must be loosely braced. As an average
over directions srs can reach 2 with a weak grip on turning, but that grip is set by the
target, so it is a lead and not a derived lattice. Three questions are with Grant: whether
the net itself or only the medium on average must be the same in every direction, whether
the medium may be an uneven packing, and whether the figure 2 should itself be checked
against general relativity first.

**2026-12-23, do the spheres move (Grant, spoken; not a ruling).** At 16:02Z he asked "Do
the spheres move?" and said "Sounds like this might be somewhere where we're making an
assumption." It is one, and it has differed between steps: every step on light, charge,
the lock and the cage held the sphere centres or left their positions out of the model,
and the bulk-to-shear step freed them, since a strain is the centres shifting. The steps
are tabled in
`research/2026-12-23_do-the-spheres-move-where-each-step-holds-the-sphere-centres-and-where-it-frees-them_note.md`,
with three ways one model could answer (the centres never move, move freely, or are heavy
to shift and light to turn) and what each costs. At 16:04Z he chose "Where uneven
packings give 2" on the next-step question; that reading is
`research/2026-12-23_bulk-twice-shear-in-uneven-packings-what-published-simulations-give_note.md`.

**2026-12-23, a turn on the push-pull wave, result.** Grant, spoken, 16:07Z: "Maybe it's a
preferred direction of circulation on the push-pull. Curl, so to speak." Test note
`research/2026-12-23_does-the-push-pull-wave-carry-a-turn-of-one-sense-the-hand-of-the-net-on-the-wave-light-does-not-use_prereg.md`
(committed before its tests were worked), result
`research/2026-12-23_the-push-pull-wave-carries-a-turn-of-one-sense-on-the-loose-net-and-it-fades-once-gripped_result.md`.
His guess holds on srs with the centres free and no grip on turning: the one wave that
travels is the push-pull wave and it is a screw of one sense, the same in every
direction, reversed on the mirror net and absent on nets with no hand. With a grip the
turning motions have a rest frequency; above it the full screw remains and below it only
a trace that fades for long waves. Nothing on the branch feels this wave, and it is found
on the medium that light was moved off, so it shows the shape he asked after and is not
the weak force.

**2026-12-23, how the spheres couple to what light travels on (item 9 brought forward).**
Grant, spoken, 16:19Z: "I think the material has both of these things, and what we're
talking about is the observed properties and the unobserved properties. And so what we
need is a way to show that the spheres are coupled to the observed properties and how
that's done, right?" He said yes to a one-page definition with its test first and asked
that Volume 9's ports and network equations be mapped onto it. Test note
`research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-a-definition-of-the-coupling-and-its-tests_prereg.md`
(committed before its tests were worked), result
`research/2026-12-23_how-the-spheres-couple-to-what-light-travels-on-light-sees-a-delay-and-an-impedance-and-spacing-alone-gives-half_result.md`.
On our net light sees a delay and an impedance on each contact and nothing else. Closing
the spacing with the contacts left alone changes both of light's lab constants equally
and slows light as seen from far off, but by half of what is measured near a mass and
with no slowing of clocks. The other half needs the delay on a contact to lengthen as the
spacing closes, which no law on the branch gives. Why the spacing should close near a
mass is not attempted. Not a ruling.

**2026-12-23, a law for the contact's delay.** Grant chose it on a card (16:37Z). Test note
`research/2026-12-23_a-law-for-the-contacts-delay-what-the-number-on-a-contact-could-be-and-what-each-reading-keeps-fixed_prereg.md`
(committed before its table was worked), result
`research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`.
Eight readings of what the number on a contact could be, each with what it keeps fixed as
the spheres close up. One passes, by construction: a fixed force on each contact with a
fixed action. A kept speed gives nothing seen from far off, a kept energy no weight, a
kept pressure two thirds of the slowing of light, and balls and springs shift the
fine-structure constant. A pattern's rest energy is then that force times its length. No
mechanism for a fixed force is given, and why the spacing closes near a mass is still not
attempted. Bookkeeping; not a ruling.

**2026-12-23, a review after three remarks.** Grant asked (16:50Z, spoken) whether the dynamics of
settling, by reflection and matching, is missing; (16:51Z, spoken) that the day's discussion be
fed back to see whether anything is to be redone or restarted; and (16:56Z, typed) which
basics of electrical engineering would shorten the search. The record, the check of what he
was answered and the review are in
`research/2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md`.
Every tested result of the day stands and nothing restarts. One thing is redone: the closing
near a mass was written as spheres sitting closer in a flat space, and a count of sections
shows that shifting the spheres of a regular net cannot give more than half the measured
slowing of light. By head; the testable parts go into the next test note. Not a ruling.

**2026-12-23, why the spacing closes near a mass.** Grant chose this step at 16:47Z. Test note
`research/2026-12-23_why-the-spacing-closes-near-a-mass-spheres-joined-by-fixed-pulls-a-count-of-sections-and-gausss-law-on-our-net_prereg.md`,
result
`research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md`.
A net of points joined by links that pull equally at every length does not hold its shape: it has
free motions that only change contact lengths, and no push-pull long wave. It resists only
turning. Round a pattern there is no steady closing. One over distance is Gauss's law on the
net for any variable whose energy opposes only differences, with a constant confirmed here.
So fixed pulls do not supply the closing and do not set the spacing. One of the two failed
tests went against the figure I had written beforehand. Not a ruling.

**2026-12-23, Feynman diagrams.** Grant asked (17:17Z, spoken) what Feynman diagrams would be
here, and (17:19Z) that it be documented in context and that one document be kept for the whole
effort. The dictionary and its check are in
`research/2026-12-23_feynman-diagrams-on-the-net-what-each-part-is-in-circuit-terms-and-what-the-branch-has-of-each_note.md`.

**2026-12-23, one document for the whole effort.** At Grant's ask of 17:19Z a single living
document was started: `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`.
It says where the effort stands and is brought up to date with every result note. This log
stays the step-by-step record.

**2026-12-23, what sets the level: tests fixed.** Grant asked whether the level could belong to the
whole net, with the background radiation and the growth of the universe taken in, offered new voxels
appearing between the others as what keeps the system going, and typed yes to one step on it. The
tests are fixed in `research/2026-12-23_what-sets-the-level-a-net-that-takes-in-spheres-as-it-stretches-the-pull-who-sets-it-and-what-stays-steady_prereg.md`
before any is worked and before any measured figure is looked up.

**2026-12-23, what sets the level: result.** Every item came out as written beforehand. A net that takes
in spheres keeps a pull per area and a spacing, not a pull on a link; it can rest only if the pull rises
faster than the spacing squared, and the bending of light needs a pull that ignores the spacing. The level
of the pull cannot follow anything that changes as the net grows, by about 1,400 times on the steadiness
of gravity's strength. Growth can only be new spheres. The level is an input. Result in
`research/2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md`;
scripts and outputs in `research/2026-12-23_spherical-voxel-working-scripts/level/`.

**2026-12-23, an outside report compared.** Grant supplied a report on equations of motion written
outside the project. It read the branch at 15:01Z, 18 commits back. Its citations of the branch are
accurate where opened and its figures recompute. It agrees on the main structure and adds three
requirements: a strain with direction in it for gravity's waves, a term that grows when a wide pattern
shrinks, and the split of the two sideways waves as a fingerprint of the law. Held against published
bounds, a bend that belongs to the medium and levels off near the electron's scale is contradicted
unless it fades above the electron's rest energy, which makes it the electron's own loop. No test was
fixed beforehand; nothing passes or fails. Note in
`research/2026-12-23_an-outside-report-on-equations-of-motion-compared-with-the-branch-where-it-agrees-what-it-adds-and-what-measurement-already-decides_note.md`;
script and output in `research/2026-12-23_spherical-voxel-working-scripts/outside-report/`.

**2026-12-23, light rides the surfaces; and the step on a voxel's core.** Asked whether he had dropped
the reading that light travels in the space between the voxels, Grant typed at 18:20Z:
"I meant that photons on such ride the surface of the voxels, or add constructive interference losslessly to the surface waves of the voxels, so it rights the boundaries, not some interstitial space."
("rights" is read as "rides".) This corrects the spoken framing of 15:16Z recorded above. It fits the
working medium as to place, since the numbers that carry light sit on the contacts, which are points of
the surfaces. No result changes: in the delay-law table his picture moves from the row for a field in
the gaps to the row for a wave on each surface, and the two rows have the same figures. He then asked,
typed, 18:21Z: "And is the transconduction of energy from the boundary to the core, but the missing level/force?" and "And this is also where we are saying chirality might’ve? That the transconduction has a preferred curl?"
Offered a paper step on the core with the curl in its definition, he typed at 18:22Z:
"Yes let’s proceed with that, let’s update the tracker/one pager first and commit then dig in"
The single living document was brought up to date first, as he asked (its sections 3.1 and 9C). The
step's test note follows in the next commit.

**2026-12-23, a voxel with a core: tests fixed.** Nine tests and a headline rule, before any is worked,
in `research/2026-12-23_a-voxel-with-a-core-can-the-exchange-between-boundary-and-core-hold-the-missing-level-and-carry-the-hand_prereg.md`.
The level half asks what a core must keep fixed for the pull to be the same at any spacing, whether the
voxel can then be at rest at every size, and what a preferred size would do to the closing near a mass.
The hand half reads "a preferred curl in the exchange" as a contact whose squeeze is tied to its twist in
one sense, and asks what waves of touching spheres then show, on five nets. Declared beforehand: the level
half is mostly bookkeeping and I expect the exchange to carry the level only as a fixed rate that is
itself the input; on the hand, what diamond does and the size of the sideways split are not known to me.

**2026-12-23, a voxel with a core: result.** All nine tests hold, as written beforehand. The exchange can
carry the level but only moves the input: a pull that is the same at any spacing, in a voxel at rest at
any size, is an exchange of energy between boundary and core at a fixed rate per length, and that rate is
the level. The one new constraint is that the core may not give the voxel a size of its own, since a
preferred size screens the closing near a mass within about a grain. A hand seated in the contact, squeeze
tied to twist, is total and shows in no frequency while the spheres slide freely, and fades as the square
of grain over wavelength once they grip, with one sign in every direction; it has no range. Result in
`research/2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md`;
scripts and outputs in `research/2026-12-23_spherical-voxel-working-scripts/core/`.

**2026-12-23, 18:49Z, was the hand chosen at the start.** Grant, typed:
"Is the chirality just the direction the first voxel chose as energy started moving through it to the surface?"
Recorded as his question; not a step, nothing worked. He was answered before any of it was checked. The
checks, mine:
(1) It fits the core step: with a handed contact the two hands give identical frequencies (line H3 of
`research/2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md`),
so the law prefers neither and a hand could only have been chosen.
(2) A turning alone is not a hand; a turning with a direction along its axis is (*standard*). Energy
moving outward while circulating is that pair, and it is the pseudoscalar the core step used. His spoken
remark of 16:04Z on forming under spin needs the outward direction added.
(3) An even outward flow drives no turn (line H1), so the choice is made where the flow is uneven.
(4) *Published*, read through a tool on 2026-12-23 and not checked by eye: C. Viedma, "Total Chiral
Symmetry Breaking during Crystallization: Who needs a 'Mother Crystal'?" (arXiv cond-mat/0407479),
reports that in the experiment of Kondepudi, Kaufman and Singh (1990) stirred crystallisation of sodium
chlorate gave a distribution with peaks "close to 100% of one or the other enantiomer", that Kondepudi
suggested one "mother" crystal seeding the rest, and that this "has been disputed recently"; Viedma's own
mixed batches, ground while regrowing, also ended all of one hand. So he was told too much when told that
the whole visible universe must descend from one seed: one ancestor is one way, and like outgrowing
unlike is another. Both need a rule the branch does not have.
(5) *Standard, from memory, not retrieved today*: a choice made independently in separate places leaves
walls between regions, and such walls across the visible universe are ruled out by their weight
(Zel'dovich, Kobzarev and Okun, 1974). In the standard theory the weak force's hand is written into the
law; theories that start even-handed and choose (Pati and Salam; Mohapatra and Senjanović) predict a
heavier carrier for the other hand, not seen so far.
(6) Not explained by it: why only the weak force shows the hand, and its range.
Formation stays set aside. The single document's section 9C carries the short form.

**2026-12-23, which nets let the sizes vary: tests fixed.** Grant, typed, 18:50Z: "Proceed", in reply to
a recommendation to take this step first of the four then on offer. Six tests and a headline rule, before
any is worked, in
`research/2026-12-23_which-nets-let-the-spheres-sizes-vary-from-place-to-place-with-every-contact-kept_prereg.md`.
The step asks on which of five nets the spheres' sizes can change from place to place with every contact
kept: how many ways, in which directions, whether a closing that falls off as one over distance can be
followed, and what change of shape it costs. Declared beforehand: every expected answer was reasoned by
head (the count of freedoms by contacts, the rule for slow waves, the exact maps that keep every angle);
two parts can hardly fail and are labelled so; and the review's finding stands that a net with the same
neighbours everywhere gives half the bending of light however the spheres shift, so the step can settle a
necessary condition and no more. It supposes a voxel has no size of its own, which is his to rule.

**2026-12-23, which nets let the sizes vary: result.** All six tests hold as written beforehand, in
`research/2026-12-23_which-nets-let-the-spheres-sizes-vary-six-contacts-or-fewer-can-follow-one-over-distance-every-net-carries-an-even-gradient-and-light-still-bends-by-half_result.md`.
SIX CONTACTS OR FEWER LET THE SIZES FOLLOW ONE OVER DISTANCE WITH EVERY SPHERE TOUCHING; EIGHT AND TWELVE
DO NOT; EVERY NET CARRIES AN EVEN GRADIENT; AND THE SAME NEIGHBOURS EVERYWHERE STILL BENDS LIGHT BY HALF.
A sphere with z contacts has 4 - z/2 freedoms left. Found: size patterns at a general wave vector 0, 0, 1,
2 and 4 on fcc, bcc, sc, diamond and srs; motions with no size changing 0, 0, 0, 2 and 6; free changes of
shape 0, 2, 3, 5 and 5; a slow size wave keeps every contact in 0, 5, 13, 21 and 21 of 21 directions; a
closing as one over distance is left 0.30 and 0.10 unmet on fcc and bcc and is met on the other three, on
sc with lines of spheres that slide past each other by 2 ln(rho_B/rho_A) however far out. Turning a piece
inside out carries an even gradient on all five with every contact kept to 2e-14. Four nets take two
colours; fcc does not. Reported: a patch free of ended rows is about 3 cm across at the Earth's surface
for a grain of 5e-28 m and 0.1 mm for the Planck length (an estimate); against Nagel and others (2015,
arXiv 1412.6954) any dependence of light's speed on the angles between contacts is below about 1.3e-10 of
full strength. Every expected answer had been reasoned by head beforehand, so the pass shows reasoning and
script agree and is not an independent check. Nothing here is carried into other notes as settled.

**2026-12-23, 19:16Z and 19:18Z, what completes the circuit.** Grant, typed:
"What completes the circuit? If energy is flowing from voxel to waves, what completes that? Black holes/phase transition? Matter formation? New voxel genesis?"
He was answered, before any of it was checked, that it has first to be settled whether the exchange goes
back and forth with no net flow, closing inside each voxel, or is a steady one-way flow needing a source
and a return; that for a one-way flow only new voxels are spread widely enough; and that the level step
already bounds growth as a drive. He replied, typed:
"Right, local and global circuits/circulation/eddy currents"
That was read for him as two scales of circulation, one inside each voxel and one through the whole net;
the reading is not his words. Recorded as his question and summary; not a step, nothing worked. The
checks, mine:
(1) The core step's fixed rate is energy per unit of spacing, not per unit of time
(`research/2026-12-23_a-voxel-with-a-core-the-exchange-carries-the-level-only-as-an-input-the-voxel-can-have-no-size-of-its-own-and-a-hand-in-the-contact-is-hidden-or-fades_result.md`,
section 3.2). It is a pull. Nothing flows while a voxel is at rest; energy passes from links to core
only while the size changes and passes back when it changes back. So on the reading that was worked the
circuit closes inside each voxel and needs no return. At rest it does not swing back and forth either,
which is plainer than he was told. It carries the level and does not set it; the level stays an input.
(2) A steady one-way flow into waves is a different model. Energy put into waves everywhere has to show
up; the pull's level cannot follow anything that changes as the net grows; and the same result note puts
the exchange's quality factor above 1.6e57.
(3) On the three candidates: waves carry energy, so a return need not sit at every voxel, and the
stricter test is whether the energy shows up at all. The level step found new voxels about 2e23 times
too slow to drive a pattern and the net's growth to set no level. Nothing on the branch supports any of
the three as a return.
(4) Eddy currents (*standard*) die away as heat in an ordinary conductor; with no loss they are a
superconductor's standing currents, the state met in the step on one angle on each sphere.
A global circuit through the whole net belongs to formation, which stays set aside.

**2026-12-23, 19:25Z, his view on what sets a voxel's size.** Grant, typed, after the result on which
nets let the sizes vary:
"The size should be determined by local reactance/stored energy and surrounding bulk medium/voxels right?"
"With a “ground state size”"
Put as a question; recorded as his view, not a ruling. He was answered from the core step's tested
screening result, mine: a voxel with a resting size of its own is a tuned tank, and a network of coupled
tanks blocks zero frequency, so a steady influence dies off within about a grain; gravity needs a network
that passes zero frequency, a quantity held only against differences between neighbours. Both halves of
his sentence can stand in one order: the surrounding voxels set how much energy a voxel holds, by sharing
it with no preferred amount, and the size is the ground state for that amount. A resting size that
ignores the neighbours cannot stand unless its stiffness is under 4e-88 of the contact's. The question
moves from whether a voxel has a size to which quantity is the free one. His spoken remark of 15:18Z,
that a filling point sets the stored energy, would pin that amount and lose the reach again. The step on
which nets let the sizes vary is untouched by this: it asks only that sizes differ from place to place.

**2026-12-23, 19:29Z, his line on the scalar part of quaternions.** Grant, typed, in reply to the answer
on what sets a voxel's size:
"Makes sense to be, seems like the scalar longitudinal portion of quarternions"
Read as "makes sense to me"; a view, not a ruling. Checked in the reading note
`research/2026-12-23_the-scalar-part-of-a-quaternion-and-the-voxels-size-grants-line-checked_note.md`
(mine, nothing computed). Right as to place: the slope of a field of shifts splits into a scalar part
(the squeeze) and a vector part (the turn), the size is a number with no direction, and its slope points
along the line to the mass. One condition from measurement: the scalar part must be bound to its
sources, like the Coulomb field, and not a third travelling wave (binary pulsar, 0.9983 give or take
0.0016). The corpus's ratified Axiom 5 already makes the bulk slot a bound response with no travelling
branch, so his line agrees with it, and the branch's hard spheres sit the same way. One limit: a single
quaternion holds no change of shape at fixed size, and gravity's measured waves are changes of shape.

**2026-12-23, about 20:10Z, what holds a wide pattern open: tests fixed.** Under his "Proceed" of
18:50Z, read as covering this step as well (he was told so). Test note
`research/2026-12-23_what-holds-a-wide-pattern-open-braces-pulls-and-what-the-electrons-weight-fixes_prereg.md`,
committed before any of its tests was worked. Seven lines: six are bookkeeping or arithmetic that can
hardly fail (the ledger of scaling, how small a signal the electron's pattern is, the balance and the one
number the weight fixes, a kept charge as the brace, a ladder of kept action and the muon, no drop by
light); one is a real test (the sign of the lattice's own correction to light's frequency on srs). Paper
only.

**2026-12-23, about 20:45Z, what holds a wide pattern open: result.** Result note
`research/2026-12-23_what-holds-a-wide-pattern-open-nothing-in-the-medium-as-it-stands-the-pattern-is-a-small-signal-only-a-kept-action-braces-it-and-the-weight-fixes-one-number_result.md`.
All seven fixed lines hold; six could hardly fail, and the real test found that the lattice's own
correction softens a narrow pattern in all 21 directions (beta from 0.2916 to 0.3472). A pattern of the
electron's weight and width is at 3.6e-31 of the medium's full scale, so no bend of the medium can hold
it; only a kept action can brace it, which needs hbar as an input; the weight then fixes one number of
the medium. A kept charge as the brace, and a ladder as the way to the muon, both fail on measurement. A
second state needs a kept number. Three kinds of answer were sorted; only a wave with a rest rate, with
nothing holding it open, is not already counted against. Two by-head figures were wrong and are
reported. No value for the muon ratio was produced. Mine, un-audited.

**2026-12-23, 19:52Z, his follow-up on one voxel, the coupling and biquaternions.** Grant, typed:
"The quarternion is specific to a single voxel right? What about the intervoxel dependency/coupling? Is that where we might need complex biquarternions?"
Questions, not rulings. Checked in section 8 of the reading note on the scalar part of a quaternion
(mine, nothing computed). Half right on the first: the four numbers sit at one voxel but are made from
differences between neighbours; a plain quaternion holds one voxel's own orientation. Yes on the second:
a contact is a delay and an impedance, a delay is a phase, and as a two-port a contact has a complex
transfer matrix of determinant one, which is a unit biquaternion; the corpus files the biquaternion as
coupling-layer notation. The division is by time, not by place. It is a language and adds no physics by
itself; gravity's waves still lie outside it.

**2026-12-23, 19:54Z and 19:55Z, the language matters, and which is small signal.** Grant, typed:
"But the language matters to contextualize right. We need to know how to do different analysis and when to use what equations right?"
"So is the quarternions large signal and complex biquarternions small signal or vice versa? How should we logically think about this"
Questions, not rulings. Answered (mine): he is right that the language is what says which analysis fits;
there are two switches, not one. Plain or complex is about time (one instant, or a delay and a wave).
Small or large signal is about adding or multiplying: small changes are vectors and add; a whole-sized
change is a quaternion of unit size and those multiply; the vector part is the small-signal limit. Charge
as a count lives where the number is of the multiplying kind (an angle). A map by question is now section
4A of the single document, to be asked in the order of his own three axes: how strong, how fast, where.

**2026-12-23, 20:03Z to 20:08Z, his proposal for what the pattern is.** Grant, spoken (machine-transcribed;
may be misheard). 20:03Z:
"I think what we're missing is what this pattern actually is. If it is an O and a knot, that's a superconducting ring. Or in real space, it could act like that. But it's also spinning itself because it's not just static, it's dynamic. And that the phase space, the 2-3 toroidal to colloidal winding is causing a topological bracing. Just like a toroid has a saturated core that ends up acting like a short short circuit. Condition is what creates the -1 coefficient of reflection if the rest of the bulk acts as a 376.73 ohm impedance in every direction."
20:05Z, asked whether to define it as the next paper step with tests fixed first:
"Yes, but let's also talk about Planck's constant. What does that describe within our hardware right now?"
20:08Z:
"Yeah, let's document whatever we need to from this, but give me a concept or an idea.
We are trying to entrain a single voxel to make an electron. But if a voxel is a sphere and the electron's real space could be imitated as a torus with a toroidal spin, so it would look like an O1 unknot in real space. But have a 2-3 phase space spin. Could an electron actually be a cavitated or inverse out or torsion voxel?"
Read: "O and a knot" as the unknot; "colloidal" as poloidal. His "Yes" is taken as the go-ahead for a paper
step and nothing more; the step on offer before it is set aside. Definition and test note
`research/2026-12-23_the-pattern-as-a-spinning-superconducting-ring-one-pierced-voxel-or-a-ring-of-many-definition-plancks-constant-in-the-hardware-and-tests_prereg.md`,
committed before any of its tests was worked: the ring defined in five elements and two forms (one pierced
voxel, or a ring of many voxels), a checked statement of what Planck's constant is in the hardware, the
check of what he was told, and nine fixed lines.

**2026-12-23, 20:12Z and 20:18Z, typed, before that note was committed.** 20:12Z:
"If the voxel is the medium, it would have a dielectric yield or a saturation point. Would the voxel get “inverted” when an avalanche energy threshold was achieved?"
A question; taken into the definition as the candidate rule for how the pattern is made. 20:18Z, in answer to
three defaults put to him (Planck's constant "it's an input, like the electron's weight, and we don't try to
derive it"; the pierced voxel as the seat with the weight and width in the pattern round it; the minus one as
what the pattern's own wave sees and not a mirror for outside light):
"1. Ok with this, but let’s make sure we say that
2. Seat and surround makes sense, but is there a better wording, like circulation vs moment?
3. What? What does failed measured scattering mean? The -1 would only be for the wave looking out right? Not for something looking in? Something looking in could see a time averaged “reflection” variance/envelope"
**Point 1 is recorded as his ruling: Planck's constant is an input, to be named as one wherever it is used.**
Points 2 and 3 are his views and questions, taken as the definition's working reading and checked in the
test note (section 2, points 12 to 14).

**2026-12-23, the ring step, result.** Result note
`research/2026-12-23_the-pattern-as-a-spinning-superconducting-ring-magnetic-flux-too-large-and-too-magnetic-electric-flux-at-the-electrons-length-a-pierced-voxel-only-the-seat-pair-making-a-gap_result.md`,
with its scripts and stored output in `research/2026-12-23_spherical-voxel-working-scripts/ring/`. Eight of the
nine fixed lines hold; one clause of the third failed on a tolerance (an exact identity fixed to one part in a
billion, missed at 1.2 because Planck's constant was typed to ten figures). A ring of whole units of magnetic
flux weighing one electron is 11,607 or 2,902 of the electron's own lengths wide and has at least 71 or 9.6
Bohr magnetons; with the electric unit it is 2.47 lengths, smaller by exactly one over four alpha squared.
One pierced voxel has a torus for its surface and can only be the seat. The making of a pair is a gap crossed,
at 1.7e-30 of a voxel's full scale. No value for the muon ratio; no winding up to 10 exceeds 16.7 times the
(2,3). Mine, un-audited; not a ruling.

**2026-12-23, 20:34Z and 20:36Z, the step on the pattern's own wave.** Grant chose "The pattern's own wave and
its rest rate" on the card asking "Choose the next paper step now that the ring is worked". The card's text
for it: "I define a wave that cannot travel outside the ring, test what in our medium gives it a rest rate,
and say whether that rate can be the electron's weight without tuning." Read as his go-ahead for that paper
step and nothing more. Two minutes later, typed:
"Anything common mode vs differential mode we could apply here? Do a quick review of EE fundamental tools and math"
"Torque constant? FoC motor drivers, ect"
Questions; the review he was given is checked point by point in the step's note. Definition and test note
`research/2026-12-23_the-patterns-own-wave-and-its-rest-rate-the-ways-a-wave-gets-one-which-the-medium-has-what-sets-the-rate-and-his-electrical-tools-applied_prereg.md`,
committed before any of its tests was worked: six fixed lines, all identities, geometry or arithmetic on
carried results.

**The step on the pattern's own wave, result.** Result note
`research/2026-12-23_the-patterns-own-wave-and-its-rest-rate-a-spring-to-ground-or-a-link-between-two-partners-the-medium-lacks-the-partner-and-the-rate-is-put-in_result.md`,
with its scripts in `research/2026-12-23_spherical-voxel-working-scripts/rest/`. All six fixed lines hold; they
are identities, geometry and arithmetic on carried results and none could have surprised. A wave gets a rest
rate by a spring to ground or by a link between two partners. The medium has the first, for light with the
spheres' angles in step, where it is ruled out. For the second, two waves of opposite hand with a link, which
is the only way that fits the electron, the net lacks the partner. The rate is put in either way: a coupling
of 5.36e-29 of the contact's stiffness, or a link of 1.06e-15 of the hop. His electrical tools, checked, are
in the language map of the living document. No value for the muon ratio. Mine, un-audited; not a ruling.

**2026-12-23, 20:49Z, the search for both hands at one level.** Grant chose "Find both hands at one level" on
the card asking "Choose the next paper step now that the missing partner is named". The card's text for it:
"I search the nets and sign rules the branch already has for two-part waves of both hands at one level as the
lowest states, by eigenvalues of fixed matrices on paper." Read as his go-ahead for that paper step and
nothing more. Definition and test note
`research/2026-12-23_both-hands-at-one-level-a-search-of-the-nets-and-hop-rules-the-branch-has-for-two-part-waves-of-both-hands-above-a-filled-sea-the-list-and-tests_prereg.md`,
committed before any of its tests was worked: eight arrangements of spheres, three hop rules, the pass
conditions, fourteen fixed lines, and a declaration of which lines were known beforehand (simple cubic with
half a turn through every square, known to pass; our own net, known from three earlier steps not to) and
which are open (diamond, ths, body-centred, face-centred).

**2026-12-23, 21:50Z, the search for both hands at one level: result.**
`research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`.
FOUND, BUT NOT ON OUR NET. Of the fourteen fixed lines, simple cubic (known beforehand) and our net (known not
to) came out as declared; the open lines found a case on diamond (half a turn through every six-ring), on the
face-centred net (half a turn through the faces of every second tetrahedron) and on ths (every ten-ring,
without one speed), and none on body-centred. All four arrangements that pass are their own mirror image. Two
lines fail as written, on a sign and a tolerance carried wrongly from two earlier results of mine; both are
traced there, and dated lines are added to those results. Seen after the tests: a pattern of hop signs gives
an even number of half-turn rings round a cell and our net's cells have three, so the pattern that works
cannot be laid on it; and a hand in the net or the rule sets the two hands at different levels. Every case
that passes holds two pairs. No value for the muon ratio. Nothing here proposes a change of net. Scripts and
saved output: `research/2026-12-23_spherical-voxel-working-scripts/hands/`.

**2026-12-23, 22:05Z, the ring as the source of the missing partner: his question, his direction, the tests.**
His question (spoken, 21:49Z): "What would happen to the handedness of a voxel if it was twisted around? Into a
toroid? With 2, 3, wouldn't each half of this object now have a different direction of handedness?" His choice
(typed, 21:51Z), to the proposal that the next step stay on our net with this as the thing to test: "Yes but
make sure the lane is fully updated and understands this direction". He chose in words; the open card is
closed on its nearest option, "Stay on our net". His word for the wave going the other way round the ring is
retrograde (typed, 21:54Z), with the question "could this explain superposition?". Definition and tests:
`research/2026-12-23_the-ring-as-the-source-of-the-missing-partner-a-voxel-twisted-into-a-toroid-prograde-and-retrograde-his-question-the-answers-given-and-the-tests_prereg.md`,
committed before any of its tests was worked: his words, the answers he was given marked unchecked, three
meanings of "hand" set apart, nine fixed lines, and a declaration that the plain geometry of the winding was
worked before the step was chosen and that every line is expected to hold.

**2026-12-23, 22:10Z, the ring as the source of the missing partner: result.**
`research/2026-12-23_the-ring-as-the-source-of-the-missing-partner-prograde-and-retrograde-sit-at-one-level-and-are-of-one-hand-no-count-keeping-link-gives-them-a-rest-rate_result.md`.
PROGRADE AND RETROGRADE ARE AT ONE LEVEL BUT OF ONE HAND, AND THE RING DOES NOT SUPPLY THE PARTNER. All nine
fixed lines hold, and every one was expected to: this checks reasoning on our net's own matrices. Seen from the
ring's own axis the (2,3) winding's outer and inner halves are opposite screws, which is the true sense of his
picture; the wave's own hand is the same on both. A wave and the same wave run backwards sit at one level under
every rule tried and have one turning number; forty links that keep the count leave the levels meeting; the
pair is the fourth way of the rest-rate step, joined only by a link that blurs the charge. The answers he was
given are judged one by one in the note's section 5. No value for the muon ratio. Scripts and saved output:
`research/2026-12-23_spherical-voxel-working-scripts/twist/`.

**2026-12-23, 22:35Z, the medium's graph and the graph of energy transfer: his question and a read-only review.**
His question (spoken, 22:14Z): "do we have the actual medium graph itself plus then the graph of the energy
transfer, or is there like a difference there?" and (22:16Z) "we need to understand how to transfer from one to
the other." Review note:
`research/2026-12-23_the-mediums-graph-and-the-graph-of-energy-transfer-how-the-older-work-used-srs-laves-and-k4-and-how-that-sits-against-the-branch_note.md`.
The older work held two different nets under these names, a three-way net with a hand as the medium and a
four-way diamond net without one for the wave engine, as two on purpose from 7 June to 3 July 2026, when his
ruling joined them. The branch has the three-way net and its net of cells; light uses both and the charge one.
The link step that he chose by card takes one more case from this: our own two nets joined across their nearest
places. No test was worked for this note.

**2026-12-23, 23:01Z, linking the two hands: defined, lines fixed, none worked.**
His choice by card (22:13Z): "Link the two hands on those nets". Test note:
`research/2026-12-23_linking-the-two-hands-on-simple-cubic-diamond-and-our-own-two-nets-what-counts-as-a-link-and-as-a-rest-rate-and-the-tests_prereg.md`.
Fourteen lines: a link's action split into a rest-rate part, a level part and a remainder; simple cubic, diamond
and, added on my reading of his words, our own net with its net of cells; and textbook checks of what he was
told, and what I told him, in answer to his spoken questions of 22:42Z to 22:52Z on impedance, the angle of the
strike and collimated flux. Nothing has been computed.

**2026-12-23, 23:21Z, linking the two hands: result.**
`research/2026-12-23_linking-the-two-hands-a-ripple-gives-a-rest-rate-on-simple-cubic-and-diamond-and-holds-the-two-copies-equal-on-our-two-nets-only-an-uneven-link-does_result.md`.
All fourteen fixed lines hold. On simple cubic and diamond a ripple is a clean link and every real link tried holds
the two copies to one rest rate (open beforehand; one expectation of mine was wrong). On our own net with its net
of cells, joined evenly, the four levels at P stay together and no even-handed link gives a rest rate; a link that
tells the two nets apart does. The textbook checks of the circuit, wall and flux statements hold. No value for the
muon. A count carried from the review note was wrong and is corrected there.

**2026-12-23, 23:38Z, a phase in the link: test note.**
`research/2026-12-23_a-phase-in-the-link-on-simple-cubic-and-diamond-can-a-link-that-tells-forwards-from-backwards-in-time-give-the-two-copies-different-rest-rates-definitions-and-tests_prereg.md`.
His choice by card at 23:28Z, and his words on a differentially coupled phase offset. Twelve lines fixed, none
worked: where changes with a phase reach on simple cubic and diamond, whether with the real links they part the two
copies, a rule of sum and difference reasoned beforehand, the one-sided case on the full matrix, and his ripple with
a phase offset. Third neighbours are in the families.

**2026-12-23, 23:53Z, a phase in the link: result.**
`research/2026-12-23_a-phase-in-the-link-a-phase-with-a-real-link-parts-the-two-copies-on-simple-cubic-and-diamond-by-a-rule-of-sum-and-difference-the-phase-must-sit-off-the-contacts-and-the-ratio-is-a-dial_result.md`.
On simple cubic and diamond a real link and a link with a phase together part the two copies, by a rule of sum and
difference checked to rounding, and can leave one with no rest rate. A link with a phase alone holds them equal, and a
phase on the contacts gives no rest rate at all; his ripple of contacts with a phase offset is relabelled away. The
measured ratio would be a dial (the two kinds matched to 0.9626 per cent). One line, a relabelling check, is not met as
written on simple cubic for a reason of wording. No value for the muon.

**2026-12-24, 00:06Z, would light notice the circulation: test note.**
`research/2026-12-24_would-light-notice-the-circulation-what-a-link-with-a-phase-leaves-in-lights-equations-the-one-angle-it-sets-and-the-measured-limits-definitions-and-tests_prereg.md`.
His choice by card at 23:56Z on 12-23. Seven lines fixed, none worked, no measured figure looked up: the angle of the
link's determinant against the dials of the last step, the turning of light's plane where that angle changes, the
family of settings that give the muon's ratio, and the measured turning of the oldest light's plane.

**2026-12-24, 00:17Z, would light notice the circulation: result.**
`research/2026-12-24_would-light-notice-the-circulation-a-uniform-one-no-its-only-trace-is-one-angle-that-drops-out-of-lights-equations-a-half-turn-step-would-turn-lights-plane-by-0.209-degrees-which-measurement-allows_result.md`.
A uniform circulation of the kind found in the last step leaves one angle and two plain weights, and a uniform angle is
not in light's equations (standard theory of a filled sea, looked up after fixing, not tested here). The angle follows
the dials to rounding on both nets. A change of it by half a turn turns light's plane by 0.209 degrees; six analyses of
the oldest light allow that and none requires it. The measured ratio leaves the angle free. One figure fixed as 0.2090
rounds to 0.2091. No value for the muon.

**2026-12-24, 02:53Z, the aim changed.** *Grant* (spoken, machine-transcribed; sent on by him in writing at 00:39Z): "let's just
ditch the whole muon objective here. I want to find a way that a physical vacuum medium can be shown to derive the
electron's characteristic behaviors. Through the epistemology that we can find the form, but the value has to be
calibrated." Item 8 of the program, the muon, is set aside with it, and so is the parallel step on a second state, whose
closing note is `research/2026-12-24_a-second-state-at-the-muon-ratio-set-aside-and-incomplete-which-lines-were-worked-which-were-checked-and-which-were-not-touched_note.md`.
Results are judged from here on whether the medium supplies the form, with every dial named.

**2026-12-24, 02:53Z, is it the surface that fills: test note.**
`research/2026-12-24_is-it-the-surface-that-fills-not-the-voxel-and-can-a-lossless-opening-hold-itself-over-without-a-supply-definitions-and-tests_prereg.md`.
His idea of 01:56Z and his transistor analogy of 02:45Z to 02:47Z. The electron's behaviors sorted by what they belong to,
and seven lines fixed, none worked: the corpus's kernel in its three uses; the pure ratio that decides whether an opening can
rest over with no supply; what one kept whole turn does to the openings of its cell on three nets; and what a filled layer
does to a slow wave.

**2026-12-24, 03:01Z, is it the surface that fills: result.**
`research/2026-12-24_is-it-the-surface-that-fills-in-kind-yes-at-one-grain-a-whole-turn-kept-inside-holds-the-cells-openings-at-or-past-their-level-with-no-supply-one-opening-alone-does-not-latch-not-yet-the-electron_result.md`.
In kind, yes, at one grain. A whole turn kept in a cell puts 120, 90 or 60 degrees on each of its openings, for three, four
or six of them, where the level is at 90; the state rests on all three nets and needs no supply. One opening alone does not
latch: the pure ratio that decides it is 1/2, 1 and 2, where 4.6 is needed. One whole turn fills at most four openings, so it
cannot fill a surface of the electron's width. The object is the grain-sized lock of 2026-12-21, not the electron. All seven
lines hold; two were open.

**2026-12-24, 03:05Z, what makes and holds the background: test note.**
`research/2026-12-24_can-the-contact-angles-alone-make-the-background-the-electrons-behaviors-rest-on-and-what-would-hold-it-there-definitions-and-tests_prereg.md`.
His choice by card at 00:19Z, read under the new aim. Six lines fixed, none worked: which ring pattern the charge's filled sea
asks for on three nets; what it costs in light's rings; whether contact angles alone, of any size, give a rest rate; and when a
ripple would form by itself.

**2026-12-24, 03:14Z, expansion, churn and a twist at every contact: test note.**
`research/2026-12-24_could-the-expansion-or-voxels-made-and-lost-all-the-time-hold-the-background-through-a-twist-at-every-contact-definitions-and-tests_prereg.md`.
His point that an even push can still be linked to something. Seven lines fixed, none worked, numbered on from the first six of
the step on what makes and holds the background.

**2026-12-24, 03:21Z, what makes and holds the background: two results.**
`research/2026-12-24_can-the-contact-angles-alone-make-the-background-no-the-charges-sea-asks-for-it-on-simple-cubic-and-diamond-but-lights-stiffness-outweighs-it-and-angles-alone-give-no-rest-rate_result.md`.
`research/2026-12-24_a-twist-at-every-contact-makes-the-background-on-diamond-and-the-closing-of-the-rings-holds-it-with-no-feed-a-one-way-turning-cannot-be-paid-for-by-the-expansion-not-on-our-net_result.md`.
All thirteen lines hold; three were open. The angles light runs on cannot make the background: the charge's sea asks for it on
simple cubic and diamond, and light's stiffness outweighs it 684 and 412 times. A twist of 120 degrees at every contact of diamond
does make it and holds itself, because the rings close at that angle only. A churn in balance keeps no turning going and the
expansion cannot pay for one. Not on our net, where the rings close with a spin-half returned as it was. Three soft waves are left.

**2026-12-24, 03:33Z, four ports or three and the voxel's inside: test note.**
`research/2026-12-24_four-ports-or-three-and-the-voxels-inside-what-an-inside-can-add-on-our-net-and-whether-a-fourth-contact-ties-our-net-to-diamond-definitions-and-tests_prereg.md`.
His questions of 03:25Z to 03:27Z. Seven lines fixed, none worked: what a dead-end inside, twisted material, a pierced voxel and the
wave's own turn can each do to the rings of our net; and whether our net is diamond with one contact at each sphere shut.

**2026-12-24, 03:50Z, four ports or three and the voxel's inside: result.**
`research/2026-12-24_our-net-is-the-four-port-net-with-one-port-shut-on-every-voxel-an-inside-alone-or-twisted-material-does-not-give-the-background-and-a-half-shut-port-sets-the-two-hands-apart_result.md`.
Our net is the four-port net with one port shut on every voxel. A dead-end inside, twisted material, a pierced voxel and the wave's own
turn were each worked and none gives our net the background. A fourth port a little shut sets the two hands apart and opens no gap.
His choice by card at 03:42Z for the next step: "Test the three extra waves".

**2026-12-24, 03:56Z, the three extra waves: test note.**
`research/2026-12-24_the-three-extra-waves-of-the-twisted-background-can-a-charge-feel-them-do-measurements-rule-them-out-and-do-fixed-ports-take-them-away-definitions-and-tests_prereg.md`.
His choice by card at 03:42Z. Seven lines fixed, none worked: what a charge feels of the waves, their wobble at rest, three measured
limits, and whether four fixed ports on a voxel take the waves away.

**2026-12-24, 03:59Z, the three extra waves: result.**
`research/2026-12-24_the-three-extra-waves-do-not-kill-the-twist-a-charge-that-rides-its-voxel-feels-none-the-oldest-light-leans-against-free-ones-and-four-fixed-ports-take-them-away_result.md`.
They do not kill the twisted background. A charge that rides its voxel feels none; free ones are leaned against by the oldest light; four
ports at fixed places on the voxel fit the background and leave no soft wave.

**2026-12-24, 04:02Z, alignment and the (2,3): test note.**
`research/2026-12-24_do-neighboring-voxels-line-up-and-is-a-2-3-wound-into-that-alignment-what-locks-the-electron-definitions-and-tests_prereg.md`.
His question of 03:27Z. Seven lines fixed, none worked: how far neighbors follow, the whole number of a (2,3), its weight at the
electron's width, its size, whether it holds charge, and a closed line that flips ring signs.

**2026-12-24, 04:09Z, alignment and the (2,3): result; fixed ports: test note.**
`research/2026-12-24_neighboring-voxels-line-up-but-a-2-3-wound-into-that-is-not-what-locks-the-electron-it-weighs-tons-shrinks-to-the-grain-and-holds-no-charge_result.md`.
Neighbors line up and that holds the background; a (2,3) wound into it is not what locks the electron.
`research/2026-12-24_four-ports-at-fixed-places-do-the-voxels-lock-in-step-and-does-that-lock-a-2-3-definitions-and-tests_prereg.md`.
His answer of 04:03Z, "Fixed makes sense", taken as the working model. Five lines fixed, none worked.

**2026-12-24, 04:12Z, ports at fixed places: result.**
`research/2026-12-24_with-four-fixed-ports-the-voxels-lock-in-step-and-a-two-and-a-three-come-out-of-the-steps-but-no-finite-pattern-of-seats-is-held_result.md`.
The voxels lock in step, twelve ways; a two and a three come out of the steps; no finite pattern of seats is held.

**2026-12-24, 04:14Z, one port locked to one neighbor: test note.**
`research/2026-12-24_one-port-locked-to-one-neighbor-is-that-pair-a-locked-stable-soliton-and-is-it-the-electron-definitions-and-tests_prereg.md`.
His idea of 04:11Z and 04:12Z. Six lines fixed, none worked: whether any level falls below the rest rate, what the pair costs, whether it catches a charge, and
what would set its size.

**2026-12-24, 04:24Z, one port locked to one neighbor: first pass, and new test note.**
`research/2026-12-24_one-port-locked-to-one-neighbor-first-pass-at-the-wrong-level-on-the-four-port-net-the-electrons-place-is-two-hops-below-the-middle_result.md`.
The first pass looked at the wrong level of the charge and does not answer his question.
`research/2026-12-24_one-port-locked-to-one-neighbor-at-the-electrons-own-level-and-where-an-uneven-drive-goes-definitions-and-tests_prereg.md`.
Eight lines at the right level, none worked, with his Y transformer and an uneven drive among them.

**2026-12-24, 04:32Z, one port locked to one neighbor: result; circulating current: test note.**
`research/2026-12-24_one-port-locked-to-one-neighbor-holds-no-charge-and-is-not-the-electron-a-voxel-with-all-four-ports-locked-does-catch-one_result.md`.
One locked port holds no charge; a voxel with all four ports locked catches one, at about 9 x 10^14 electrons, with nothing yet to keep it locked.
`research/2026-12-24_circulating-current-as-the-2-3-lock-four-ys-as-a-tetrahedron-of-ports-a-ring-of-voxels-and-three-docked-voxels-definitions-and-tests_prereg.md`.
His circulating current, four Ys on the ports, and three docked voxels. Six lines fixed, none worked.

**2026-12-24, 04:41Z, circulating current as the (2,3) lock: result.**
`research/2026-12-24_circulating-current-as-the-2-3-lock-his-tetrahedron-of-ports-is-real-turns-are-held-only-round-open-ports-nothing-picks-two-and-three-and-the-twist-gives-one-and-two_result.md`.
His tetrahedron of ports is real on the four-port net. Turns are held only round open ports, nothing picks two and three, and the twist gives one and two. Six lines hold, five of them bookkeeping or textbook.

**2026-12-24, 04:44Z, a locked center, its four neighbors, trapped turns and a constant pressure: test note.**
`research/2026-12-24_a-locked-center-its-four-neighbors-trapped-turns-and-a-constant-pressure-on-the-ports-can-they-hold-each-other-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked.

**2026-12-24, 04:53Z, a locked center with four neighbors: result; one superconducting coat with a break: test note.**
`research/2026-12-24_a-locked-center-with-four-neighbors-trapped-turns-can-shut-it-exactly-the-caught-charge-is-pointlike-the-neighbors-keep-three-ports-open-and-a-constant-pressure-sets-a-size-but-locks-no-voxel_result.md`.
Eight of nine lines hold. Trapped turns can shut the center exactly, the caught charge is pointlike, the group is far too heavy, and a constant pressure sets a size but locks no voxel.
`research/2026-12-24_one-superconducting-coat-over-every-voxel-and-port-with-a-break-in-it-is-that-the-surface-light-rides-and-can-a-break-trap-a-turn-definitions-and-tests_prereg.md`.
Four lines fixed, none worked.

**2026-12-24, 04:55Z, one superconducting coat with a break in it: result.**
`research/2026-12-24_one-superconducting-coat-is-the-surface-light-already-rides-in-step-on-each-voxel-and-loose-across-the-ports-and-one-blocked-voxel-traps-no-current-round-its-outside_result.md`.
The coat is the surface light already rides, in step on each voxel and loose across the ports. One blocked voxel traps nothing round its outside; the turns belong on the center's own skin. Three of four lines hold.

**2026-12-24, 05:05Z, the weight of a one-voxel lock, and whether a (2,3) could take it away: test note.**
`research/2026-12-24_can-a-lock-of-one-voxel-ever-weigh-as-little-as-an-electron-every-way-its-cost-could-stop-counting-and-whether-a-2-3-could-take-it-away-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked. The voxel-size step, worked apart: `research/2026-12-24_nothing-in-the-medium-sets-the-voxels-size-the-old-figure-is-a-right-ceiling-air-showers-lower-it-energy-is-the-better-handle-and-the-four-port-electron-needs-one-more-hop_result.md`.

**2026-12-24, 05:08Z, the weight of a one-voxel lock, and whether a (2,3) could take it away: result.**
`research/2026-12-24_a-lock-of-one-voxel-can-never-be-the-electron-its-cost-cannot-be-paid-screened-or-pushed-lightly-and-a-2-3-round-its-ports-only-adds-to-it_result.md`.
A lock of one voxel can never be the electron in this medium: its cost cannot be paid, tuned, screened or pushed lightly. A (2,3) adds to it. A winding can count states that cost nothing, but the link's four parts let them go. Eight of nine lines hold; the ninth fails for the positron at the largest rate.

**2026-12-24, 05:11Z, the (2,3) as a knotted line: test note.**
`research/2026-12-24_the-2-3-as-a-knotted-line-can-it-cross-itself-what-would-hold-its-size-where-does-the-charge-sit-and-what-does-it-weigh-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked.

**2026-12-24, 05:21Z, the (2,3) as a knotted line: result.**
`research/2026-12-24_the-2-3-in-the-link-brings-six-units-of-whole-charge-and-not-one-nothing-holds-its-size-and-the-plain-wave-is-lighter-four-open-ports-make-the-links-four-parts-alike_result.md`.
In the link it brings whole charge, six units and not one. Nothing found holds its size, its charge is spread, and the plain wave is lighter. A line of the net's own parts can cross itself at no cost. Four open ports make the link's four parts alike. Six of eight lines hold.

**2026-12-24, 05:25Z, a standing wave that sees narrowed ports, as what makes the ripple: test note.**
`research/2026-12-24_a-standing-wave-that-sees-narrowed-ports-at-its-maxima-can-the-vacuums-lowest-state-settle-into-the-ripple-by-itself-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked.

**2026-12-24, 05:39Z, a standing wave and ports that answer to it, as what makes the ripple: result.**
`research/2026-12-24_a-standing-wave-can-make-the-ripple-by-itself-if-its-ports-open-where-it-is-strong-not-if-they-narrow-its-size-is-a-very-fine-dial-and-made-by-the-sea-alone-it-would-have-been-seen_result.md`.
Ports that open where the vacuum's own standing wave is strong make the clean ripple; ports that narrow there never do. The size is a dial matched to 3 parts in 10^29. Made by the sea alone the ripple would already have been seen. Five of nine lines hold, one more only when carried to the electron's rate.

**2026-12-24, 08:10Z, does a loaded port open or choke, by Volume 9: test note.**
`research/2026-12-24_does-a-loaded-port-open-or-choke-volume-9s-own-equations-put-to-what-makes-the-ripple-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked.

**2026-12-24, 08:18Z, does a loaded port open or choke, by Volume 9: result.**
`research/2026-12-24_volume-9-prints-both-answers-for-a-loaded-port-the-level-hardly-loads-it-the-flow-chokes-it-or-opens-it-with-nothing-to-stop-it-so-none-of-its-laws-makes-the-small-ripple_result.md`.
The volume prints both answers. By the level beside it a port opens, thousands of times too weakly. By the flow it chokes, or opens and runs to its limit. None gives a small ripple. Seven of eight lines hold, two of them bookkeeping; the open one fails.

**2026-12-24, 10:13Z, the ripple put in and the list checked on one medium: test note.**
`research/2026-12-24_with-the-ripple-put-in-by-hand-does-one-medium-carry-the-whole-list-of-the-electrons-behaviors-at-once-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked.

**2026-12-24, 10:19Z, the ripple put in and the list checked on one medium: result.**
`research/2026-12-24_with-the-ripple-put-in-one-medium-carries-the-form-of-the-whole-list-at-once-but-it-holds-four-electrons-where-nature-has-one-and-that-rules-it-out-as-it-stands_result.md`.
As form the list holds with everything in at once. The medium holds four electrons where measurement allows one, so it is ruled out as it stands. What parts the copies comes before what makes the ripple. All nine lines hold, two of them bookkeeping.

**2026-12-24, 10:24Z, one port on each voxel more open than the rest, and one electron: test note.**
`research/2026-12-24_one-port-on-each-voxel-more-open-than-the-rest-does-the-four-port-net-then-hold-exactly-one-electron-with-one-speed-in-every-direction-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked.

**2026-12-24, 10:32Z, one port on each voxel more open than the rest, and one electron: result.**
`research/2026-12-24_one-odd-port-to-a-voxel-gives-exactly-one-electron-but-it-marks-an-axis-in-space-that-light-would-show-and-no-even-way-to-share-the-odd-ports-was-found_result.md`.
All one way, the medium holds exactly one electron with the right inertia and magnet, and marks an axis in space that light would show. Shared four ways, the smallest cubic pattern has a hand and never holds one electron, and no even pattern was found. Seven lines hold, one fails, one had nothing to be tested on.

**2026-12-24, 14:45Z, four alike ports balanced against the voxel's own store: test note.**
`research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-is-there-exactly-one-electron-with-one-speed-in-every-direction-and-nothing-set-for-it-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; several known by head and said so.

**2026-12-24, 14:50Z, four alike ports balanced against the voxel's own store: result.**
`research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`.
One electron, one speed and $g=2$ in every direction, light even, and no ripple, twist or further hop. Each voxel needs two inside states, and nothing holds the balance that sets the weight. All eight lines hold; most could hardly fail.

**2026-12-24, 14:53Z, an odd port forming in one place on the even medium: test note.**
`research/2026-12-24_an-odd-port-forming-in-one-place-on-the-even-medium-does-that-form-an-electron-definitions-and-tests_prereg.md`.
Seven lines fixed, none worked by script; some known by head and said so.

**2026-12-24, 15:01Z, an odd port forming in one place on the even medium: result.**
`research/2026-12-24_an-odd-port-forming-in-one-place-does-not-form-an-electron-it-makes-no-charge-and-holds-none-and-a-wide-one-holds-a-charge-only-in-a-medium-so-soft-that-atoms-would-show-it_result.md`.
An odd port makes no charge and holds none at any strength. A wide hollow could hold one only in a medium so soft that positronium would show it. All seven lines hold, against the idea. The main debt is what holds the balance.

**2026-12-24, 15:16Z, the voxel as a black box: test note.**
`research/2026-12-24_the-voxel-as-a-black-box-what-must-its-four-ports-do-for-one-electron-with-nothing-assumed-inside-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; much known by head and said so.

**2026-12-24, 15:21Z, the voxel as a black box: result.**
`research/2026-12-24_the-voxel-as-a-black-box-open-to-one-mode-and-shorted-to-another-at-one-frequency-gives-exactly-one-electron-whatever-is-inside-and-nothing-at-small-signal-holds-the-balance_result.md`.
A voxel open to the common mode and shorted to the half mode at one frequency gives exactly one electron, whatever is inside. The two inside states are not needed. Nothing at small signal holds the balance. Six lines hold and two fail as written.

**2026-12-24, 15:26Z, defects in the net: test note.**
`research/2026-12-24_defects-in-a-four-port-net-what-crystallography-allows-and-whether-any-of-them-is-the-electron-definitions-and-tests_prereg.md`.
Seven lines fixed, none worked by script; some known by head and said so.

**2026-12-24, 15:31Z, defects in the net: result.**
`research/2026-12-24_defects-in-a-four-port-net-no-missing-voxel-slip-or-whirl-is-the-electron-but-a-port-turned-the-wrong-way-makes-a-pair-of-opposite-whole-charges-heavy-until-shared-over-the-net_result.md`.
No missing voxel, slip, wrong stacking or whirl carries a charge. A port turned the wrong way makes a pair of opposite whole charges that act by Coulomb's law, heavy until shared over the net. Five lines hold and two fail as written.

**2026-12-24, 15:35Z, spin one-half and exclusion as black boxes: test note.**
`research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-what-must-the-ports-do-definitions-and-tests_prereg.md`.
Six lines fixed, none worked by script; most known by head and said so.

**2026-12-24, 15:39Z, spin one-half and exclusion as black boxes: result.**
`research/2026-12-24_spin-one-half-and-exclusion-as-black-boxes-half-a-unit-of-turning-at-each-contact-and-a-sign-by-order-at-each-voxel-neither-brings-the-other-but-the-electron-needs-both_result.md`.
Spin one-half is half a unit of turning at each contact, either way round; exclusion is a sign by order at each voxel. At the ports neither brings the other, but the medium's one electron needs both. Both are put in. Six lines hold, most of them known by head.

**2026-12-24, 16:01Z, what holds the balance: test note.**
`research/2026-12-24_what-holds-the-balance-regulate-the-flow-flip-a-direction-a-mirror-rule-two-hard-stops-or-a-row-of-waves-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; several known by head and said so.

**2026-12-24, 16:05Z, what holds the balance: result.**
`research/2026-12-24_what-holds-the-balance-not-a-regulator-but-a-flip-hardware-that-only-flips-gives-at-least-four-electrons-and-one-is-held-by-two-hard-stops-on-one-rail-or-some-thirty-waves-side-by-side_result.md`.
A flip and not a regulator. Hardware that only flips gives at least four electrons; one electron is held by two hard stops on one rail, or by some thirty waves side by side at each port, where its weight is a fixed factor to the power of a count. Stops and row are put in. Nine lines hold.

**2026-12-24, 16:33Z, whether a voxel's surface carries the row: test note.**
`research/2026-12-24_does-a-voxels-surface-carry-the-row-of-waves-one-smooth-surface-and-a-coat-with-some-thickness-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; some known by head and said so.

**2026-12-24, 16:39Z, whether a voxel's surface carries the row: result.**
`research/2026-12-24_one-smooth-surface-does-not-carry-the-row-of-waves-but-a-coat-with-some-thickness-that-runs-on-through-every-port-does-and-with-sheets-that-grow-outward-it-finds-its-own-balance_result.md`.
One smooth surface does not. A coat with some thickness that runs on through every port does, and with sheets that grow outward it finds its own balance. The even medium's two states are the two lowest patterns of one wave on the surface, as long as the next patterns are kept out. Eight lines hold.

**2026-12-24, 16:44Z, light with the coat in place: test note.**
`research/2026-12-24_light-with-the-coat-in-place-does-one-light-stay-free-and-even-when-the-coat-runs-on-through-every-port-definitions-and-tests_prereg.md`.
Seven lines fixed, none worked by script; some known by head and said so.

**2026-12-24, 16:53Z, light with the coat in place: result.**
`research/2026-12-24_with-the-coat-in-place-one-light-stays-free-even-and-without-a-hand-the-coats-own-sea-ties-its-sheets-together-and-the-electron-stays-light-if-the-store-sits-low-enough_result.md`.
One light stays free and even, the coat's own filled sea ties its sheets, and no coat of this kind gives light a hand. The electron stays light under the push of all the lights if the store sits low enough. Six lines hold and one fails, the coat's way.

**2026-12-24, 16:57Z, the higher surface patterns in the coat: test note.**
`research/2026-12-24_the-higher-surface-patterns-let-into-the-full-coat-does-exactly-one-light-electron-survive-definitions-and-tests_prereg.md`.
Seven lines fixed, none worked by script; what is known from the last steps is said.

**2026-12-24, 17:05Z, the higher surface patterns in the coat: result.**
`research/2026-12-24_with-all-the-surface-patterns-let-in-the-coat-as-it-stood-loses-its-light-electron-and-if-the-ports-keep-the-spin-locked-to-the-surface-as-one-smooth-surface-would-it-holds-exactly-one-again_result.md`.
The coat as it stood loses its light electron once all patterns are in. If the ports keep the wave's spin locked to the surface, as one smooth surface would, it holds exactly one again; that was found after the fixed lines had failed. Two lines hold and five fail.

**2026-12-24, 17:22Z, one smooth surface with necks: test note.**
`research/2026-12-24_one-smooth-surface-with-a-neck-at-every-port-is-there-a-neck-width-that-gives-exactly-one-light-electron-definitions-and-tests_prereg.md`.
Seven lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 17:29Z, one smooth surface with a neck at every port: result.**
`research/2026-12-24_round-voxels-joined-by-smooth-necks-give-no-light-electron-and-a-surface-on-which-voxels-and-gaps-are-alike-gives-exactly-one_result.md`.
Round voxels joined by smooth necks give no light electron at any neck width; all seven fixed lines fail. A surface on which voxels and gaps are alike gives exactly one, held there by symmetry; that was found after the fixed lines had failed.

**2026-12-24, 18:18Z, the matched surface: test note.**
`research/2026-12-24_the-matched-surface-does-light-stay-free-on-it-what-does-the-charges-field-do-and-does-the-one-light-electron-survive-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 18:31Z, the matched surface: result.**
`research/2026-12-24_on-the-matched-surface-light-stays-free-the-charge-keeps-coulombs-field-and-the-one-light-electron-survives-but-nothing-ties-its-top-speed-to-lights_result.md`.
All nine lines hold, five of them known by head. Light is free as two waves if its magnetic part passes through voxels and gaps; the charge has Coulomb's field; the electron's rest rate is the surface speed times the mean bend, and it survives its own push if the two sides are alike. Nothing ties its top speed to light's.

**2026-12-24, 18:40Z, signal tools.**
`research/2026-12-23_spherical-voxel-working-scripts/signal_tools/README.md`.
A band map, a steady-state network analyzer and a reader for time records, checked against known answers. No test lines; tools only.

**2026-12-24, 19:01Z, the two speeds: test note.**
`research/2026-12-24_why-would-the-electrons-top-speed-be-lights-six-possible-reasons-on-the-matched-surface-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 19:19Z, how a pair is made: test note.**
`research/2026-12-24_how-an-electron-and-a-positron-are-made-on-the-matched-surface-network-equations-with-light-as-the-drive-auto-resonance-and-a-phased-array-definitions-and-tests_prereg.md`.
Ten lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 19:32Z, the two speeds: result.**
`research/2026-12-24_nothing-in-the-matched-surface-ties-the-electrons-top-speed-to-lights-of-six-reasons-only-an-electron-made-of-lights-own-wave-passes-and-that-wave-brings-no-charge-half-spin-or-sharpness_result.md`.
Six of eight lines hold; one fails in its second half and one has a last clause that is not shown. Of six reasons for the electron's top speed to be light's, only one passes: that the electron is made of light's own wave, held in place. That wave alone brings no charge, half spin, exclusion or sharpness, and nothing yet shows that it can hold itself.

**2026-12-24, 19:43Z, a steady push on the voxels' surface: test note.**
`research/2026-12-24_a-steady-push-on-the-voxels-surface-can-it-supply-the-bend-that-is-the-electrons-weight-does-the-shape-hold-and-how-strong-would-it-have-to-be-definitions-and-tests_prereg.md`.
Ten lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 19:45Z, how a pair is made: result.**
`research/2026-12-24_on-the-matched-surface-two-photons-make-a-pair-under-the-measured-conditions-and-as-strongly-the-mismatch-is-the-bend-strong-light-moves-the-line-up-and-one-photon-alone-stays-whole_result.md`.
Nine of ten lines hold. The mismatch is the bend of the surface and is there before the light. Two photons lift a filled wave across the gap in two steps, under the measured conditions and as strongly as the textbook. Exclusion makes light a converter. Auto-resonance matters for strong light, sweeping up. The line on one photon alone fails in the surface's favor: it stays whole, and very fast electrons would shed light instead. The two speeds are still set equal by hand.

**2026-12-24, 20:05Z, trapping light's own wave: test note.**
`research/2026-12-24_can-lights-own-wave-hold-itself-in-place-a-slow-spot-a-self-made-slow-spot-and-a-wall-for-a-standing-and-a-whirling-wave-definitions-and-tests_prereg.md`.
Six lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 20:13Z, trapping light's own wave: result.**
`research/2026-12-24_light-cannot-hold-itself-in-place-by-slowing-a-wall-holds-it-at-one-size-and-weight-if-it-whirls-but-a-wall-that-keeps-light-in-keeps-light-out-and-x-rays-find-no-such-ball-round-an-electron_result.md`.
Five of six lines hold; one fails in its first half as worded. Slowing never closes a trap for light. A wall holds a whirling wave at one size and weight, with the right inertia, but a wall that keeps light in keeps light out, and X-rays find no such ball round an electron.

**2026-12-24, 20:14Z, half spin, exclusion and light out of linking: test note.**
`research/2026-12-24_can-half-spin-exclusion-and-light-come-out-of-how-lines-are-linked-on-the-matched-surface-and-could-new-voxels-bring-it-definitions-and-tests_prereg.md`.
Fourteen lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 20:19Z, a steady push on the voxels' surface: result.**
`research/2026-12-24_a-steady-one-sided-push-gives-the-electrons-weight-its-form-if-the-voxels-surface-resists-bending-tension-alone-cannot-hold-voxel-and-gap-alike-and-that-push-is-neither-the-expansions-nor-a-rate-of-forming_result.md`.
All ten lines hold, about half known by head. A steady one-sided push gives the electron's weight its form if the surface resists bending; tension alone cannot hold voxel and gap alike; the push is neither the expansion's own nor a rate. What tells a voxel from a gap, and what makes the surface stiff, are open.

**2026-12-24, 20:27Z, a medium that pushes hard on itself: test note.**
`research/2026-12-24_can-a-medium-that-pushes-hard-on-itself-near-a-voxel-pull-the-electrons-top-speed-and-lights-together-definitions-and-tests_prereg.md`.
Six lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 20:32Z, a medium that pushes hard on itself: result.**
`research/2026-12-24_a-medium-that-pushes-hard-on-itself-could-tie-the-electrons-top-speed-to-lights-but-not-with-charge-nor-on-the-surface-as-it-stands-it-takes-another-push-strong-over-a-long-stretch-and-far-closer-voxels_result.md`.
Five of six lines hold; one has a last clause that is not shown. Such a medium could tie the two top speeds, but charge cannot, and hard pushing by itself can drive speeds apart. It takes another push that stays strong over more than twenty factors of 2.72 in length, with the electron and light both made of it, and voxels thousands of times closer.

**2026-12-24, 20:36Z, the two top speeds set by hand, and a second working of the main results: test note.**
`research/2026-12-24_the-two-top-speeds-set-equal-by-hand-his-choice-and-todays-main-results-worked-a-second-time-by-other-methods-definitions-and-tests_prereg.md`.
Six lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 20:45Z, a second working of the main results: result.**
`research/2026-12-24_todays-main-results-stand-when-worked-a-second-time-by-other-methods-the-electrons-wave-its-weight-from-the-bend-lights-two-waves-the-trap-and-the-chain-and-the-bend-need-not-be-even_result.md`.
All six lines hold. New code and other methods give the same figures for the electron's wave, its weight from the bend, light's two waves, the trap and the chain. The weight is the mean bend on a film of uneven bend too. The same hand wrote both workings.

**2026-12-24, 20:46Z, what tells a voxel from a gap: test note.**
`research/2026-12-24_what-tells-a-voxel-from-a-gap-what-the-electrons-own-wave-demands-of-the-two-sides-how-large-the-difference-is-and-what-each-cause-would-show-in-measurements-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 20:47Z, half spin, exclusion and light out of linking: result.**
`research/2026-12-24_half-spin-and-exclusion-both-come-from-one-yes-or-no-rule-about-a-lines-twist-and-light-does-not-notice-it-new-voxels-hand-the-rule-on-but-can-neither-make-it-nor-choose-it_result.md`.
Thirteen of fourteen lines hold, seven of which could hardly fail; one fails as expected. On the voxels' surface one yes-or-no rule, one full twist in a line counts minus, gives half spin and exclusion together, and light does not notice it. New voxels hand the rule on and do not make it. Spin tied to motion, equal top speeds and the neutral particles are not supplied.

**2026-12-24, 21:09Z, half a unit at the end of a row of turning voxels: test note.**
`research/2026-12-24_does-a-row-of-touching-voxels-each-turning-in-whole-units-have-half-a-unit-at-its-end-and-does-the-contact-tie-it-to-the-ends-motion-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 21:17Z, what tells a voxel from a gap: result.**
`research/2026-12-24_one-electron-on-the-voxels-surface-means-voxel-and-gap-are-two-unlike-states-of-one-medium-a-one-sided-push-then-comes-by-itself-but-likeness-can-no-longer-be-why-they-are-nearly-equal-and-light-cannot-tell-which-is-which_result.md`.
Of nine lines six hold, two fail and one holds in its first half only. One electron on the voxels' surface asks for two unlike states of one medium, and those bring a one-sided push with them. Exactly alike sides give electrons without weight only in even numbers. Light cannot tell which side is which. What holds the two states so nearly at one energy is open.

**2026-12-24, 21:52Z, what could hold voxel and gap so nearly at one energy: test note.**
`research/2026-12-24_what-could-hold-voxel-and-gap-so-nearly-at-one-energy-a-pot-at-the-boil-a-pile-at-its-edge-a-rule-of-the-medium-rare-whole-turns-of-lights-field-or-a-finer-grain-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; what is expected by head is said. Not chosen by Grant; worked while the card waits.

**2026-12-24, 22:05Z, half a unit at the end of a row of touching voxels: result.**
`research/2026-12-24_a-row-of-touching-voxels-that-turn-in-whole-units-has-half-a-unit-at-its-end-because-each-shares-its-unit-with-two-neighbors-and-voxels-that-roll-tie-it-to-motion-but-exclusion-does-not-come-with-it_result.md`.
Seven of eight lines hold; one fails in its second half, on the good side. Every voxel shares its whole unit evenly between two neighbors, so half a unit is left over at an end. A contact on which voxels can roll ties it to the end's motion. Exclusion, and why a voxel on a line carries a unit, are not supplied.

**2026-12-24, 22:06Z, what can be said from the boundary alone: test note.**
`research/2026-12-24_what-can-be-said-from-the-boundary-alone-which-results-follow-from-how-the-surface-connects-which-from-its-symmetry-shape-size-or-rule-and-which-say-something-about-the-inside-definitions-and-tests_prereg.md`.
Six lines fixed, none worked by script; what is known or expected is said.

**2026-12-24, 22:11Z, what can be said from the boundary alone: result.**
`research/2026-12-24_the-boundary-alone-carries-the-results-how-it-connects-gives-lights-two-waves-symmetry-gives-one-speed-every-way-the-electrons-weight-needs-its-shape-and-of-the-inside-light-tells-only-that-one-side-is-open_result.md`.
Three lines hold and three fail in part. How the surface connects gives light its two waves; symmetry gives one speed every way; the electron's weight needs the shape; of the inside light tells only that at least one side lets its magnetic part through. The day's results are sorted that way.

**2026-12-24, 22:18Z, what could hold voxel and gap so nearly at one energy: result.**
`research/2026-12-24_a-pot-at-the-boil-holds-the-push-but-not-the-electrons-weight-which-is-the-amount-of-steam-and-for-one-electron-voxel-and-gap-can-be-held-or-be-exactly-alike-but-not-both_result.md`.
Of eight lines six hold and two fail as worded. Boiling holds the push and not the electron's weight. For a single electron the two sides of the boundary can be held or be exactly alike, not both. What is left is no grain at all, a row, a value set by hand, or a partner.

**2026-12-24, 22:35Z, a line as a pair of wires: test note.**
`research/2026-12-24_does-a-line-with-a-current-out-along-one-edge-and-back-along-the-other-tie-spin-to-motion-by-the-one-rule-about-a-full-twist-definitions-and-tests_prereg.md`.
Seven lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 22:47Z, which partner lets voxel and gap be exactly alike: test note.**
`research/2026-12-24_which-partner-lets-voxel-and-gap-be-exactly-alike-a-twin-or-the-up-and-down-quarks-the-weight-as-a-leak-between-the-two-sides-and-what-it-costs-definitions-and-tests_prereg.md`.
Ten lines fixed, none worked by script; what is expected by head is said. Not chosen by Grant; worked while the card waits.

**2026-12-24, 23:13Z, which partner lets voxel and gap be exactly alike: result.**
`research/2026-12-24_with-a-partner-voxel-and-gap-can-be-exactly-alike-and-the-electrons-weight-is-the-small-difference-between-them-the-partner-nature-offers-is-the-up-and-down-quark-together-and-the-price-is-a-proton-that-may-decay_result.md`.
Of ten lines seven hold and three fail as worded. With a partner voxel and gap can be exactly alike, and the small difference between them is the electron's weight and stays small by itself. The count allows the up and the down quark together. The price is a proton that may decay, and nobody has built such a medium.

**2026-12-24, 23:16Z, a line as a pair of wires: result.**
`research/2026-12-24_a-line-with-a-current-out-along-one-edge-and-back-along-the-other-gives-half-spin-exclusion-and-the-tie-to-motion-by-one-rule-if-the-strip-is-limp-and-its-wires-are-whole_result.md`.
All seven lines hold; four of them could hardly fail. Running time backward swaps the go and the return current, which is the strip turned over; twice is a full twist and counts minus. So one rule gives half spin, exclusion and the tie of spin to motion, if the strip is limp and its wires stay whole. Not supplied: the minus, the pair of currents, and one light electron.

**2026-12-24, 23:33Z, if the boundary differs from place to place: test note.**
`research/2026-12-24_if-the-boundary-differs-from-place-to-place-what-light-and-the-electron-would-do-and-how-much-difference-measurement-leaves-room-for-definitions-and-tests_prereg.md`.
Six lines fixed, none worked; what is known or expected is said.

**2026-12-24, 23:40Z, if the boundary differs from place to place: result.**
`research/2026-12-24_if-the-boundary-differs-from-place-to-place-measurement-leaves-it-very-little-room-light-finds-patches-of-any-width-alike-and-the-electron-averages-the-bend-over-its-own-length_result.md`.
All six lines hold. Random patches of any width are alike in light's speed to a few parts in $10^{19}$, single voxels to one in $10^{12}$. The electron averages the bend over its own length. Where the bend changes sign a wave with no weight runs along the wall.

**2026-12-24, 23:45Z, one light electron at the end of a two-wire line: test note.**
`research/2026-12-24_does-an-end-that-reaches-into-voxel-and-gap-leave-just-one-light-electron-and-what-then-has-to-run-along-its-two-wires-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; what is expected by head is said.

**2026-12-24, 23:48Z, stock-take on the electron's list.**
`research/2026-12-24_stock-take-on-the-electrons-list-every-behavior-has-a-form-on-paper-two-half-electrons-carry-them-and-joining-the-two-is-the-biggest-open_note.md`.
Every behavior has a form on paper, stability in part. Two half-electrons carry them, and joining the two is the biggest open. One statement of the step before is corrected there.

**2026-12-24, 23:49Z, the boundary has to tremble: test note.**
`research/2026-12-24_the-boundary-has-to-tremble-does-its-own-shaking-hold-voxel-and-gap-level-does-it-leave-a-small-offset-and-which-pushes-fade-or-grow-on-the-way-out-definitions-and-tests_prereg.md`.
Seven lines fixed, none worked by script; what is expected by head is said. Grant's choice of 23:29Z.

**2026-12-25, 00:05Z, the whole list on one medium: test note.**
`research/2026-12-25_the-whole-list-on-one-medium-can-voxel-and-gap-be-unlike-for-the-electron-and-alike-for-the-medium-and-which-of-two-spec-sheets-carries-the-list-definitions-and-tests_prereg.md`.
Two spec sheets, sides unlike and sides alike. Eight lines fixed, none worked; what is known or expected is said.

**2026-12-25, 00:25Z, the whole list on one medium: result.**
`research/2026-12-25_the-whole-list-fits-on-one-medium-if-voxel-and-gap-are-unlike-and-the-electrons-weight-is-then-a-trim-that-any-one-part-can-upset-like-sides-hold-it-by-their-make-but-lack-a-built-partner_result.md`.
All eight lines hold. With voxel and gap unlike and the electron alone, one medium carries the list, and the weight is a trim. With like sides the weight is nought by the make, but the partner has not been built. It rests on the count of section 9CD.

**2026-12-25, 00:33Z, one supply for every part of the one medium: test note.**
`research/2026-12-25_one-supply-for-every-part-of-the-one-medium-what-it-has-to-feed-what-can-still-upset-the-electrons-weight-and-whether-it-leaves-one-dial-for-each-value-that-is-calibrated-definitions-and-tests_prereg.md`.
Four kinds of parts, three ratios, three values put in by hand. Six lines fixed, none worked by script; what is known or expected is said.

**2026-12-25, 00:36Z, an end that reaches into voxel and gap: result.**
`research/2026-12-25_an-end-that-reaches-into-voxel-and-gap-leaves-exactly-one-light-electron-if-what-runs-along-its-two-wires-is-the-same-for-electron-and-positron-as-power-is-and-none-with-an-electric-current_result.md`.
Six of eight lines hold; two fail, and neither touches the count. On the voxels' surface exactly one light electron is left, if what runs along the two wires is the same for electron and positron, as power is. An electric current leaves none. Not supplied: the minus, the flow and its turning, why the two sides are unlike and so nearly balanced, and a top speed equal to light's.

**2026-12-25, 00:40Z, the boundary has to tremble: result.**
`research/2026-12-25_the-boundarys-own-shaking-loosens-the-hold-on-voxel-and-gap-but-if-the-net-holds-only-the-voxels-it-leaves-a-small-steady-offset-which-is-the-electrons-weight-if-the-boundary-is-very-hard-to-shake_result.md`.
Of seven lines four hold and three fail as worded. The shaking loosens the hold on voxel and gap, so the boundary has to be hard to shake. Between like sides it leaves no offset; if the net holds only the voxels it leaves a small steady one, which would be the electron's weight for a boundary some $10^{14}$ times harder to shake than Planck's constant alone would make it. Screening creeps on through waves without weight, which the boundary does not have.

**2026-12-25, 00:44Z, one supply for every part of the one medium: result.**
`research/2026-12-25_one-supply-for-every-part-keeps-the-electrons-weight-still-and-leaves-one-dial-for-each-of-the-three-values-set-by-hand-but-the-charges-own-field-cannot-pay-for-a-lines-end_result.md`.
All six lines hold. With one supply the electron's weight keeps still, and three ratios are left to calibrate: 1/137, the equal top speeds, the weight. The charge's own field cannot pay for the end of a line.

**2026-12-25, 00:55Z, do equal top speeds fix 1/137: test note.**
`research/2026-12-25_do-equal-top-speeds-fix-one-over-137-what-light-and-the-electrons-end-could-share-and-what-that-would-give-definitions-and-tests_prereg.md`.
With equal speeds 137 is light's stiffness in the electron's own moves. Two ways for the two to have one source. Six lines fixed, none worked by script.

**2026-12-25, 00:56Z, does free light need the rule that a full twist counts minus: test note.**
`research/2026-12-25_if-lines-break-by-themselves-on-one-side-does-free-light-need-the-rule-that-a-full-twist-counts-minus-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; what is expected by head is said.

**2026-12-25, 01:04Z, do equal top speeds fix 1/137: result.**
`research/2026-12-25_equal-top-speeds-do-not-fix-one-over-137-they-make-it-lights-stiffness-in-the-electrons-own-moves-lights-parts-never-move-a-lines-end-and-moving-ends-give-light-too-little_result.md`.
No. With equal speeds 137 is light's stiffness in the electron's own moves. Light's parts never move a line's end, and moving ends give light too little. Five of six lines hold.

**2026-12-25, 01:05Z, what forces the thirds of a quark's charge: test note and result.**
`research/2026-12-25_can-the-boundary-between-voxel-and-gap-carry-thirds-as-a-twist-a-slip-a-corner-or-a-knot-and-does-anything-force-a-three-definitions-and-tests_prereg.md`,
`research/2026-12-25_whole-units-give-exact-thirds-at-the-corners-of-a-patch-because-a-layer-of-the-four-port-net-hangs-by-three-ports-and-leaves-one-out-while-a-twist-a-slip-a-closed-line-and-the-protons-knot-do-not_result.md`.
Twelve lines fixed, ten hold, two fail as worded. Whole units give exact thirds at the corners of a patch in one layer of the four-port net. A twist, a slip, a closed line and AVE-Core's proton knot do not. In a fixed net such a patch points somewhere, which rules it out as a proton; a flake that floats free is not worked.

**2026-12-25, 01:08Z, the hard-to-shake boundary put to the test: test note.**
`research/2026-12-25_the-hard-to-shake-boundary-put-to-the-test-the-two-top-speeds-what-holds-the-voxels-in-place-and-whether-voxel-and-gap-can-be-alike-at-rest-by-their-make-definitions-and-tests_prereg.md`.
Six lines fixed, none worked by script; what is expected by head is said. Not chosen by Grant.

**2026-12-25, 01:09Z, data sheet of the working medium.**
`research/2026-12-25_data-sheet-of-the-working-medium-its-parts-what-each-one-carries-the-limits-it-works-within-what-would-break-it-and-the-open-risks_note.md`.
Parts, what each carries, limits, what would break it, open risks. Nothing new worked. The worst risk: contacts that hold several strips, and the count of one electron.

**2026-12-25, 01:15Z, one light electron among several lines: test note.**
`research/2026-12-25_is-there-still-exactly-one-light-electron-when-every-contact-holds-several-lines-definitions-and-tests_prereg.md`.
1/137 asks for crowded contacts; the count of one electron was made with empty ones. Six lines fixed, none worked by script.

**2026-12-25, 01:23Z, light and the rule that a full twist counts minus: result.**
`research/2026-12-25_where-lines-break-by-themselves-free-light-needs-the-rule-that-a-full-twist-counts-minus-without-it-their-ends-run-in-step-as-in-a-superconductor-and-light-stops_result.md`.
Seven of eight lines hold; one fails in its last words, by one medium of 222. Where lines break by themselves, light is free only with the minus. Without it their ends run in step, as in a superconductor. Not supplied: what makes a medium count minus, and what makes an end cost less than nothing on one side.

**2026-12-25, 01:40Z, one light electron among several lines: result.**
`research/2026-12-25_several-lines-on-every-contact-leave-one-light-electron-one-over-137-asks-for-some-forty-to-sixty-lanes-and-with-only-two-a-second-electron-wave-comes-close_result.md`.
The count of one electron stands on crowded contacts. 1/137 asks for some 40 to 60 lanes on a contact. Five of six lines hold; the one on two lanes was set wrongly.

**2026-12-25, 01:45Z, can the patch float free: test note and result.**
`research/2026-12-25_can-the-patch-float-free-a-flake-with-nothing-in-order-around-it-one-quark-with-one-antiquark-and-what-has-to-be-set-by-hand-definitions-and-tests_prereg.md`,
`research/2026-12-25_letting-the-patch-float-free-does-not-save-it-a-flake-keeps-its-thirds-in-a-mess-but-cannot-hold-just-one-quark-and-one-antiquark-and-nothing-in-the-net-makes-it-cheap_result.md`.
Six lines fixed, five hold, one fails in its last part. A flake keeps its thirds with nothing in order around it, but it cannot hold just one quark and one antiquark, and nothing in the net makes it cheap. The corner of a patch is out as a picture of the quark; the rule of corners stays.

**2026-12-25, 01:46Z, can new voxels that start in every gap make lines break on one side: test note.**
`research/2026-12-25_if-voxel-and-gap-are-the-same-stuff-can-the-steady-push-of-a-new-voxel-starting-in-every-gap-make-lines-break-on-one-side-and-leave-one-light-electron-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; what is expected by head is said.

**2026-12-25, 01:47Z, lines that change lanes: test note.**
`research/2026-12-25_how-easily-may-lines-on-a-contact-change-lanes-before-the-electron-or-one-over-137-is-lost-definitions-and-tests_prereg.md`.
How fast may lines on a contact swap lanes before the electron or 1/137 is lost? Five lines fixed, none worked by script.

**2026-12-25, 01:56Z, lines that change lanes: result.**
`research/2026-12-25_lines-on-a-contact-may-change-lanes-but-five-times-less-readily-than-a-lines-end-slides-up-to-there-the-electron-and-one-over-137-hardly-notice-past-it-the-contact-gives-way-at-once_result.md`.
Lines may swap lanes five to seven times less readily than an end slides one grain. Past that the contact gives way at once. Three of five lines hold, two fail in one half each.

**2026-12-25, 02:01Z, the electron's latch: test note.**
`research/2026-12-25_does-the-electrons-latch-stay-closed-with-nothing-moving-what-would-open-it-and-what-would-that-cost-definitions-and-tests_prereg.md`.
Grant's question: does the latch stay closed with nothing moving? Four lines fixed, none worked by script.

**2026-12-25, 02:05Z, the electron's latch: result.**
`research/2026-12-25_the-latch-stays-closed-with-nothing-moving-and-needs-no-supply-only-a-positron-opens-it-while-the-electrons-low-weight-its-spread-field-and-its-spin-do-need-moves_result.md`.
The latch, a count of lines, stays closed with nothing moving and needs no supply. Only a positron opens it. The low weight, the spin and the spread of the field do need moves. Three of four lines hold.

**2026-12-25, 02:06Z, the hard-to-shake boundary put to the test: result.**
`research/2026-12-25_the-hard-to-shake-boundary-stands-on-paper-if-voxels-and-gaps-are-tied-alike-and-voxels-are-heavier-alike-at-rest-by-their-make-but-why-a-voxel-is-heavier-is-not-known-and-the-two-top-speeds-are-still-set-equal-by-hand_result.md`.
All six lines hold, the first after an error of the coverings is taken out. By the rule fixed beforehand the idea stands on paper: voxels tied to voxels and gaps to gaps with the same springs, voxels heavier. The two sides are then exactly alike at rest, and the boundary's own shaking alone gives the electron its weight. Links and heavier voxels are put in; the two top speeds are still set equal by hand, now with the shaking included; the partner is open. Not chosen by Grant.

**2026-12-25, 02:32Z, three strands on every contact: test note and result.**
`research/2026-12-25_can-one-whole-unit-come-apart-into-three-alike-parts-a-contact-as-a-cable-of-three-strands-with-light-as-its-common-mode-definitions-and-tests_prereg.md`,
`research/2026-12-25_three-strands-on-every-contact-that-nothing-tells-apart-give-a-quark-exact-thirds-and-keep-them-in-but-the-three-is-put-in-and-the-strands-need-a-stiffness-of-their-own_result.md`.
Nine lines fixed, all hold, seven of them known by head. Three strands that nothing tells apart, with light as what they have in common, give a quark an exact third and keep it in. The three is put in, none of the four-port net's own threes does it alone, and the strands need a stiffness of their own.

**2026-12-25, 02:37Z, new voxels that keep starting in every gap: result.**
`research/2026-12-25_new-voxels-that-keep-starting-in-the-gaps-pull-every-voxel-alike-so-lines-break-in-the-voxels-only-and-one-light-electron-is-left-if-the-stuff-resists-changes-of-shape-for-good_result.md`.
Seven of eight lines hold; one fails in its middle part. With voxel and gap one and the same stuff, the push of new voxels in the gaps makes lines break in the voxels only and leaves one light electron at the surface. Not supplied: why an end costs just nothing where nothing pushes, what holds the new voxels back, and what makes a medium count a full twist as minus.

**2026-12-25, 02:41Z, why one boundary would have two slightly different sides: test note.**
`research/2026-12-25_why-would-one-boundary-have-two-slightly-different-sides-its-own-weight-a-little-off-its-middle-whether-its-thickness-can-hold-the-net-and-what-could-put-the-weight-on-one-side-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; what is expected by head is said. Not chosen by Grant.

**2026-12-25, 03:16Z, an electron as the same thing as a quark on another strand: test note and result.**
`research/2026-12-25_is-an-electron-the-same-thing-as-a-quark-on-another-strand-four-strands-with-one-odd-as-three-phase-wires-and-a-neutral-definitions-and-tests_prereg.md`,
`research/2026-12-25_an-electron-and-a-quark-can-be-the-same-thing-the-loose-end-of-one-line-on-four-strands-and-the-odd-strand-is-the-one-the-vacuums-own-filling-sits-on-but-the-filling-is-put-in_result.md`.
Ten lines fixed, all hold, eight of them known by head. With four strands to a contact every particle of matter is the loose end of one line, and the electron's strand is the odd one because the vacuum's own filling, pairs of right-handed ends, sits on it. That gives the charges, one light, half a unit of spin for every quark and lepton and a reason why the weak push takes hold of left halves only. The four strands and the filling are put in; the electron's weight and the proton's safety are not given. The coordinator picked this step, not Grant.

**2026-12-25, 03:35Z, why one boundary would have two slightly different sides: second test note and result.**
`research/2026-12-25_the-trembling-lined-up-the-heavy-ends-of-flat-walls-does-it-do-so-on-the-four-port-net-itself-and-is-a-steady-bend-left-there-two-more-lines_prereg.md`,
`research/2026-12-25_one-boundary-can-have-two-slightly-different-sides-if-its-own-weight-sits-a-little-off-its-middle-its-trembling-then-leaves-the-electrons-small-steady-bend-and-can-line-the-heavy-ends-up-but-it-has-to-flow-sideways_result.md`.
Ten lines, two of them fixed after the first eight were worked. Three hold as worded, seven fail; the rule fixed beforehand is met. A boundary whose own weight sits a little off its middle is alike from both sides at rest, holds the net by its thickness, and is left with a small steady bend by its own trembling, which would be the electron's weight. The trembling can line up the heavy ends of its pieces by itself, on the four-port net too. A boundary whose pieces keep their neighbors keeps a hundredth of the bend, so it has to flow sideways. Not supplied: why one end is heavier, one top speed for the electron and light, a place for the weak charge. Not chosen by Grant.

**2026-12-25, 03:47Z, can a voxel that turns one notch each time a charge crosses a contact make the minus by itself: test note.**
`research/2026-12-25_can-a-voxel-with-four-fixed-ports-that-turns-one-notch-each-time-a-charge-crosses-a-contact-make-charges-exclude-each-other-with-no-rule-about-order-or-twist-put-in-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; what is known or expected by head is said.

**2026-12-25, 04:03Z, what the vacuum is filled with, as the ground of a three-phase line: test note and result.**
`research/2026-12-25_what-is-the-vacuum-filled-with-the-filling-as-the-ground-of-a-three-phase-line-what-an-electrons-charge-is-measured-from-and-whether-the-mediums-own-ends-could-make-such-a-ground-definitions-and-tests_prereg.md`,
`research/2026-12-25_an-electrons-charge-is-a-voltage-above-the-vacuums-own-ground-and-that-ground-sets-an-electron-free-the-mediums-own-ends-hold-all-four-strands-equally-and-cannot-make-the-ground-by-themselves_result.md`.
Eight lines fixed; six hold, two fail. In the picture of four strands an electron's charge is its voltage above a ground that the vacuum's filling holds, and the same ground sets it free where quarks stay locked up. The medium's own ends do not make that ground: like pairs never come first, and whatever a sea of ends gathers into takes hold of all four strands equally strongly. Added after: one neutral partner on every voxel could make it and would leave just the fifteen kinds that are seen; it is put in. I picked this step; Grant can redirect it.

**2026-12-25, 04:05Z, can a bend still turn the electron's halves into each other: test note.**
`research/2026-12-25_can-a-bend-of-the-boundary-still-turn-the-electrons-left-half-into-its-right-half-if-the-weak-force-grips-only-the-left-one-the-bend-alone-a-coat-alone-both-together-and-two-depths-of-a-coat-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; what is expected by head is said. Not chosen by Grant.

**2026-12-25, 04:24Z, voxels that turn one notch each time a charge crosses a contact: result.**
`research/2026-12-25_a-voxel-with-four-fixed-ports-and-half-a-unit-of-turning-that-turns-one-notch-each-time-a-charge-crosses-makes-charges-exclude-each-other-with-no-rule-about-order-put-in_result.md`.
Seven of nine lines hold; one fails in its first figure, one on how loosely voxels have to sit. With half a unit of turning on every voxel, charges have the levels of charges that exclude each other, and no rule about order is put in. Not supplied: why a crossing turns a voxel, why a voxel has half a unit, the electron's own half unit, and one medium for this and for the one light electron.

**2026-12-25, 04:33Z, can a bend still turn the electron's halves into each other: result.**
`research/2026-12-25_the-bend-by-itself-is-out-as-the-electrons-weight-it-turns-each-half-into-its-own-twin-it-can-still-switch-on-an-even-coat-for-electron-up-and-down-and-two-depths-of-a-thick-coat-reach-all-nine-weights_result.md`.
Nine lines: seven hold, two fail in part. A bend by itself is out as the electron's weight, since it keeps the label that the weak force grips and turns each half into its own twin. With the twins hidden a mismatch of voxel and gap weighs nothing. A coat that grips both sides alike gives nothing either, and gives the coat's level times the bend with one, for electron, up and down. Two depths of a coat of sheets reach all nine weights with stores that differ by 6 to 25 per cent, one setting by hand for each. That something hides the twins is taken as given. Not chosen by Grant.

**2026-12-25, 04:46Z, what can hold the ground that an electron's charge is measured from: test note and result.**
`research/2026-12-25_can-something-on-each-voxel-hold-the-ground-that-an-electrons-charge-is-measured-from-a-voxels-own-half-unit-of-spin-and-line-ends-without-a-twist-what-spreads-and-what-gathers-definitions-and-tests_prereg.md`,
`research/2026-12-25_line-ends-without-a-twist-can-hold-the-ground-that-an-electrons-charge-is-measured-from-and-an-electron-is-then-a-twist-on-the-grounded-wire-but-which-wire-they-gather-on-hangs-on-very-little_result.md`.
Nine lines fixed; all hold, and I had all of them by head. A voxel's own half unit of spin cannot hold the ground. Ends of lines without a twist can: they gather by themselves, and with a label on the lines one light stays free. An electron is then a twist on the grounded wire. Added after: if the same stuff also turns the hands, the top quark's trembling favors two strands and no light, unless like ends are preferred by 4 parts in 10,000 of their push. I picked this step; Grant can redirect it.

**2026-12-25, 04:51Z, can one kind of voxel do it all: test note (Grant's choice of 04:32Z).**
`research/2026-12-25_can-one-kind-of-voxel-with-four-fixed-ports-that-turns-when-a-charge-crosses-exclude-hold-one-light-electron-let-light-run-and-gain-by-turning-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; what is known or expected by head is said.

**2026-12-25, 05:10Z, do the electron's two halves sit on the two sides of the boundary: test note.**
`research/2026-12-25_do-the-electrons-two-halves-sit-on-the-two-sides-of-the-boundary-what-sets-the-two-depths-what-keeps-both-equally-fast-and-what-the-weak-force-does-to-that-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; what is expected by head is said. Not chosen by Grant.

**2026-12-25, 05:52Z, what ties an electron's twist to its charge: test note and result.**
`research/2026-12-25_what-ties-an-electrons-twist-to-its-charge-half-of-it-on-the-twisted-end-itself-and-half-in-the-vacuums-coat-around-it-as-two-nets-with-a-tie-definitions-and-tests_prereg.md`,
`research/2026-12-25_half-of-an-electrons-charge-sits-on-the-twisted-end-itself-and-half-lies-in-the-vacuums-coat-around-it-and-it-stays-with-the-twist-because-nothing-light-can-carry-it-without-one_result.md`.
Nine lines fixed; all hold, and I had all of them by head. Three met measured numbers. Read as a circuit, the standard theory puts half of an electron's charge on the twisted end itself and half in the vacuum's coat around it, over some $10^{-17}$ m. LEP2 found $0.40\pm0.01$ of a unit on a left half where the count is 0.40 and a whole point would give 1. The charge stays with the twist because the lightest thing that has one without a spin of a half weighs 273 electrons. By the count of ends an electron without its twist is a W. I picked this step; Grant can redirect it.

**2026-12-25, 06:11Z, do the electron's two halves sit on the two sides of the boundary: result.**
`research/2026-12-25_the-electrons-two-halves-can-sit-on-the-two-sides-of-the-boundary-as-mirror-images-equally-fast-and-light-since-they-hardly-meet-but-the-weak-force-breaks-the-mirror-so-the-other-side-needs-one-of-its-own_result.md`.
Nine lines: seven hold, two fail in part, each in a size. One strand through the boundary holds a left-handed wave on the voxel's side and a right-handed wave on the gap's side, mirror images of each other and equally fast without a setting. The electron's weight is how seldom its wave crosses; one number, put in, sets both depths. The weak force on one side only parts their top speeds by 1 per cent in a vacuum with a grain in space, far beyond what a magnet on a thread allows. Either the other side has a weak force of its own, hidden at a low level, or the two speeds are set equal by hand. A clock that ticks makes the parting a little larger, and no net with a fixed number of ports has a rule against it (added after). That something hides the twins, or that they never arise, is taken as given. Not chosen by Grant.

**2026-12-25, 06:21Z, can one kind of voxel do it all: result (Grant's choice of 04:32Z).**
`research/2026-12-25_one-kind-of-voxel-with-four-fixed-ports-can-exclude-hold-one-light-electron-and-let-light-run-and-its-vacuum-gains-when-its-voxels-turn-but-what-sits-on-the-voxel-and-the-balance-are-put-in_result.md`.
Six of nine lines hold; three fail in one figure or one part each. On one kind of voxel charges exclude each other, one light electron is left and light runs, and the vacuum gains when its voxels turn. Where the swap is weak even plain charges would take up the turning by themselves. Not supplied: why the store balances the ports, where half a unit comes from, a reason for the voxel's own rule for two charges on it, and whether a vacuum of plain charges would take up both rules at stronger swaps.

**2026-12-25, 06:37Z, does exclusion come by itself: test note (the coordinator's pick at 06:22Z).**
`research/2026-12-25_does-exclusion-come-by-itself-a-vacuum-of-charges-that-count-plain-in-every-way-weighed-against-one-whose-charges-exclude-each-other-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; what is known or expected by head is said.

**2026-12-25, 06:47Z, what sets how thick the coat is, and with it how light the electron is: test note.**
`research/2026-12-25_what-sets-how-thick-the-coat-is-and-with-it-how-light-the-electron-is-a-layer-between-voxel-and-gap-in-which-the-medium-is-neither-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; what is expected by head is said. Not chosen by Grant.

**2026-12-25, 07:19Z, whether voxels can make the vacuum's coat by themselves: test note and result.**
`research/2026-12-25_can-voxels-make-the-vacuums-coat-by-themselves-loads-that-turn-a-voxel-as-they-cross-loads-that-do-not-and-turns-without-a-load-on-one-kind-of-voxel-definitions-and-tests_prereg.md`,
`research/2026-12-25_voxels-can-make-the-vacuums-coat-out-of-the-loads-that-make-electrons-if-some-cross-without-turning-the-voxel-one-kind-goes-in-and-the-others-stay-out_result.md`.
Nine lines fixed; eight hold, one fails. A load that turns every voxel it crosses is an electron or a quark. A load that crosses without turning anything can join a coat that fills the vacuum. With one kind of load the coat comes by itself once crossing without a turn is 0.17 times as easy as with one. If all kinds share the voxel's one turn, one kind goes in and the others stay out. What failed: more kinds were to make it harder; small blocks worked exactly say the opposite, so averages are no guide there, and whether one voxel can serve a whole family is open. Put in: that a load can cross without a turn. I picked this step; Grant can redirect it.

**2026-12-25, 07:33Z, what sets how light the electron is, a layer between voxel and gap: result.**
`research/2026-12-25_a-layer-between-voxel-and-gap-in-which-the-medium-is-neither-can-set-how-light-the-electron-is-and-the-medium-gives-it-its-thickness-but-a-medium-that-ripples-by-itself-holds-a-net-with-three-ports-not-four_result.md`.
Nine lines: seven hold, two fail in part, each in a size. The boundary is a layer in which the medium is neither voxel nor gap, with a half of the electron on each face, and the weight is how much leaks through. The medium gives the layer its thickness, so one per cent on a dial changes the weight by 8 to 22 per cent and not 3.7-fold, and nothing very small is put in beside the level of 174 GeV. The necks put a floor under the weight. A published medium that ripples by itself does this too and sets the voxel's size, but it holds a net with three ports and not one with four (added after). That something hides the twins is taken as given. Not chosen by Grant.

**2026-12-25, 07:58Z, a side test, whether a boundary with three ports gives the electron its left and its right half: test note.**
`research/2026-12-25_a-side-test-does-a-boundary-with-three-ports-give-the-electron-its-left-and-its-right-half-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; what is expected by head is said. Not chosen by Grant.

**2026-12-25, 08:35Z, does exclusion come by itself: result (the coordinator's pick at 06:22Z).**
`research/2026-12-25_on-this-voxel-exclusion-comes-by-itself-a-vacuum-whose-charges-exclude-each-other-lies-lower-than-one-whose-charges-count-plain-by-two-ways-of-weighing-but-that-no-two-share-a-place-is-put-in_result.md`.
Five of eight lines hold, three fail. On the voxel of the last step a vacuum whose charges exclude each other lies lower than one whose charges count plain, by 0.14 to 0.17 hop a voxel and as far as two estimates can tell. The two rules pay only together, and there can be a hill on the way. Not supplied: a proof, the way there, where half a unit of turning comes from, why no two charges share a place, and what is lowest at strong swaps, where plain charges may run in step.

**2026-12-25, 08:41Z, a side test, whether a boundary with three ports gives the electron its left and its right half: result.**
`research/2026-12-25_a-boundary-with-three-ports-does-not-give-the-electron-its-two-halves-the-wave-hardly-notices-how-the-net-is-wound-a-side-test_result.md`.
Nine lines: seven hold, one fails, one fails in its second half. It does not. The wave on one side of such a boundary leans to one hand by 1 part in 500 at the most, where the W asks for 0.998, because the electron's wave at rest has the same spin all over the net and only sees averages. So the hand has to be in the stuff itself, which can sit on four ports. Four open ports stay the working assumption. Looked ahead, a first run: voxel and gap as the left-wound and the right-wound form of one stuff hold one half each as exact mirror images. That the stuff is wound is put in. Not chosen by Grant.

**2026-12-25, 09:35Z, voxel and gap as the left-wound and the right-wound form of one stuff: test note.**
`research/2026-12-25_voxel-and-gap-as-the-left-wound-and-the-right-wound-form-of-one-stuff-what-has-to-be-wound-how-the-two-forms-meet-and-what-kind-of-stuff-it-takes-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked by script; what is expected by head is said. Not chosen by Grant.

**2026-12-25, 09:36Z, where does half a unit come from: test note (the coordinator's pick at 08:38Z).**
`research/2026-12-25_where-does-half-a-unit-come-from-a-pointer-on-each-voxel-that-stands-at-one-of-its-four-ports-and-has-whole-units-only-definitions-and-tests_prereg.md`.
Nine lines fixed, none worked by script; what is known by hand, by a small script or by head is said.

**2026-12-25, 10:04Z, voxel and gap as the left-wound and the right-wound form of one stuff: result.**
`research/2026-12-25_voxel-and-gap-can-be-the-left-wound-and-the-right-wound-form-of-one-stuff-if-the-wall-between-them-is-wound-too-and-the-steps-through-it-turn-the-electrons-spin_result.md`.
Eight lines: seven hold, one fails in its numbers. They can be, and are then exactly alike, if the wall between them is wound too, left on the one side and right on the other. A third state between them that is not wound leaves the electron 550 to 9,200 times too heavy at any thickness tried. The steps through the wall have to turn the electron's spin; plain ones may be 41 per cent as strong, or six tenths with one more setting, where a real wound crystal has four to five times as many. The twins sit in the middle of the wall and are as open as before. Not chosen by Grant.

**2026-12-25, 10:26Z, the same said without sheets: a mark and a check.**
`research/2026-12-25_voxel-and-gap-can-be-the-left-wound-and-the-right-wound-form-of-one-stuff-if-the-wall-between-them-is-wound-too-and-the-steps-through-it-turn-the-electrons-spin_result.md`, its mark and section 15; test note `research/2026-12-25_can-the-wound-wall-be-said-without-sheets-as-what-the-two-sides-of-one-boundary-and-their-ports-must-do-definitions-and-tests_prereg.md`.
The result above puts sheets into a voxel, which goes against what Grant has said of a voxel's inside and is Grant's to allow. Nothing more is built on them until Grant has said. Seven lines, all hold: with one wave through each port the electron's weight is again the miss of a balance, set by hand to 3 parts in a million, whatever is inside; with some six waves side by side on each side of the boundary, settings no finer than a tenth do it, and nothing is said of the inside. Such ports are an assumption too.
Since 10:37Z the work goes on with some six waves side by side at each port as a trial. The project's coordinator picked it at 10:27Z. Grant has not ruled on it and can reverse it. The six is put in and not predicted: the electron's weight fixes only the loss over the whole row.

**2026-12-25, 11:45Z, how many waves a port can pass before light's own line is full: result.**
`research/2026-12-25_a-port-can-pass-some-fifteen-waves-a-side-for-each-kind-of-particle-before-lights-own-line-is-full-so-six-are-allowed-and-lights-377-ohms-pick-no-number_result.md`; test note `research/2026-12-25_how-many-waves-can-a-port-pass-before-lights-own-line-is-overloaded-and-do-the-vacuums-377-ohms-give-the-number-definitions-and-tests_prereg.md`.
On the trial of question 49, which Grant has not ruled on. Seven lines: five hold, one holds only for the settings that it lists, one fails in its second half by 4 per cent. Every charged wave that a port lets through loads light's line, also one too heavy ever to be made. With the trial's steps the line is full at some 15 waves on each side for each kind of particle, 12 to 15 with the other forces' lines. So the six are allowed. Nothing picks them, and they stay a number put in. They come to 288 waves at each port in all. The coat alone is ruled out as what makes the two unseen waves in the middle heavy, unless each step favors the right hand by some hundred to one.

**2026-12-25, 15:35Z, where does half a unit come from: result (the coordinator's pick at 08:38Z).**
`research/2026-12-25_half-a-unit-can-come-from-whole-ones-a-pointer-that-stands-at-one-of-a-voxels-four-ports-makes-charges-exclude-each-other-and-a-voxel-among-its-neighbors-settles-on-that-by-itself_result.md`.
Seven of nine lines hold, two fail in part. A pointer that stands at one of a voxel's four ports has whole units only, and does what the half unit put in before did: charges exclude each other. A voxel among its neighbors settles on it by itself. The electron's own half unit can come from the same pointer, at the price that a film of the vacuum run backwards is alike only with charges exchanged. Not supplied: why a voxel has a pointer, what holds the half that is left over, the endless vacuum, where charge comes from, and why no two charges share a place.

**2026-12-25, 15:53Z, what do the halves do that are left over on every voxel: test note (the coordinator's pick at 15:36Z).**
`research/2026-12-25_what-do-the-halves-do-that-are-left-over-on-every-voxel-held-round-closed-rings-or-lined-up-definitions-and-tests_prereg.md`.
Eight lines fixed, none worked for the endless vacuum; what is known by hand, by a small script or by head is said.

**2026-12-25, 16:18Z, is the electron's lightness renormalization, after Grant's remark: result.**
`research/2026-12-25_renormalization-is-what-loads-lights-line-but-it-does-not-make-the-electron-light-the-known-forces-pass-its-grip-on-nearly-unchanged-and-a-steady-loss-would-take-an-unknown-push-and-two-numbers-in-place-of-one_result.md`; test note `research/2026-12-25_can-the-electrons-lightness-be-renormalization-a-steady-loss-from-scale-to-scale-instead-of-six-waves-put-in-at-each-port-definitions-and-tests_prereg.md`.
Eight lines: six hold, one fails in its second half, one for the heavier waves of its range. What a wave of a port takes up of light's line is QED's renormalization of the charge. But all known forces together change the electron's grip on the coat by less than a tenth of a neper on the way from a voxel to 174 GeV, where 12.7 are asked for, and no push of light's kind that takes both halves alike can make a weight fall. An unknown push could, with some ten times the top quark's grip, and would put in two numbers in place of the trial's six. Added after: the trial's six waves a port do not go together with one line a port.

**2026-12-25, 16:46Z, can the vacuum's own noise, shaped by voxel edges, set its bias, and is the vacuum linked or locked, Grant's questions: test note and result.**
`research/2026-12-25_noise-at-a-voxels-edges-can-hold-the-vacuums-bias-on-or-off-but-not-make-it-small-only-a-push-that-feeds-itself-can-for-electric-charge-the-vacuum-is-locked-for-the-weak-label-linked-and-the-electron-gets-no-small-mismatch_result.md`; test note `research/2026-12-25_can-the-vacuums-own-noise-reshaped-at-a-voxels-edges-switch-on-its-bias-the-way-a-superconductor-does-is-the-vacuum-linked-or-locked-and-does-the-electron-get-a-small-mismatch-definitions-and-tests_prereg.md`.
Fourteen lines: eleven hold, one holds only for a thin crowd, two fail in one clause each. At one voxel's edges noise holds the bias at 174 GeV off or pushes it to the voxel's own level, so 174 GeV would be a balance to 20 digits. A weak pull does nothing in the empty vacuum, because it has no levels at the mark. A crowd of loads would bring a superconductor's law back but makes the W and the Z too slow; lines put the small number in by hand; a push that feeds itself, with the bias as its slide, stands, set to 1 part in 27. Electric charge is locked and the weak label linked, and one voxel is undecided on both sides. Noise leaves the electron no small mismatch.

**2026-12-25, 17:01Z, must the electron run as fast as light, because of one highway, two halves or 376.73 ohms, Grant's ideas: test note and result.**
`research/2026-12-25_one-highway-ties-the-electrons-top-speed-to-lights-only-until-its-charge-pushes-a-pair-of-halves-is-not-light-and-377-ohms-is-right-for-the-field-an-electron-carries-and-34-times-too-small-for-its-own-wave_result.md`; test note `research/2026-12-25_must-the-electron-run-as-fast-as-light-because-both-use-one-surface-because-light-is-made-of-two-halves-or-because-both-see-377-ohms-definitions-and-tests_prereg.md`.
Thirteen lines: eleven hold, two fail in one clause each. If voxels, contacts, windows and gaps all hand on at one rate, an electron-like wave runs as fast as light, and half a unit of spin asks for it. The electron's own field then leaves 0.03 to 0.13 per cent between its parts and light, or 0.93 if light has a line on every half step. A pair of halves has the weak label or no spin along its way. Light as a ripple of the sea misses by 0.5 to 0.7 per cent. The 377 ohms hold for the carried field, and the electron's own wave has 12,906. Equal top speeds stay a number set by hand.

**2026-12-25, 17:22Z, what do the halves do that are left over on every voxel: result (the coordinator's pick at 15:36Z).**
`research/2026-12-25_the-halves-left-over-on-every-voxel-are-tied-round-closed-rings-and-point-nowhere-as-long-as-a-pointer-wanders-less-than-about-a-twelfth-as-strongly-as-two-pointers-grip-each-other-and-line-up-if-it-wanders-more_result.md`.
Six of eight lines hold, one fails in part, one fails. If a voxel's pointer moves only when a charge crosses, every closed ring of voxels keeps a sign that nothing can change, and the left-over halves point nowhere. If it also wanders by itself, more than about a twelfth as strongly as two pointers grip each other, they line up. It needs the working assumption that no voxel has a state of its own. Not supplied: what holds a pointer in place and lets it slip a little, what makes the grip, a strong grip, and whether a new voxel finds the right signs.

**2026-12-25, 17:35Z, what does it cost if the vacuum's bias is small for nothing, the coordinator's pick at 16:50Z: test note and result.**
`research/2026-12-25_a-bias-that-is-small-for-nothing-costs-every-grip-on-it-eight-db-a-decade-or-more-from-the-voxel-down-the-electron-can-pay-that-and-the-top-quark-can-not-so-a-push-that-feeds-itself-carries-the-bias-and-not-the-weights_result.md`; test note `research/2026-12-25_if-the-vacuums-bias-is-small-for-nothing-how-fast-does-every-grip-on-it-fade-on-the-way-from-a-voxel-does-that-fit-the-electron-and-the-top-quark-and-what-does-a-push-that-feeds-itself-ask-of-four-ports-definitions-and-tests_prereg.md`.
Twelve lines: ten hold, three of them with a remark, one fails and one fails in one clause. Whatever shields the bias from the voxels' noise makes every particle's grip on it fade, by at least 8.1 to 8.3 dB on each decade of scale at 3.5e-29 m (a published limit, worked again with my own code). The electron, the up and the down quark can pay from a plain contact at the voxel, the muon, the strange and the charm quark from the strongest, the tau, the bottom and the top quark not. A push that feeds itself can so carry the bias and not the weights, and it excludes the row at the voxel as the maker of the electron's lightness. It asks for a second set of turns at every contact, loads with a label that keeps their halves apart, and one more new thing far below the voxel's level. Lanes that hold a whole line each can not be that push. Energy ledger: at rest nothing goes in or out, a fade costs a grip and no energy, and what the vacuum as a whole weighs stays unpaid on either way. No support for voxels.

**2026-12-25, 17:35Z, section 9KA corrected after an independent check (the coordinator's pick).**
`research/2026-12-25_what-an-independent-check-corrects-in-the-step-on-what-sets-the-vacuums-bias_note.md`. No verdict falls. Of the ways looked at only a push that feeds itself stands with what is measured; the side that noise takes on four ports hangs on the ratio of the hops, and a first-order term had been left out; the crowd of loads is out by the long W's from top quarks' decays; a trim of 1 in 19 stands beside the 1 in 27; a push of a hundredth of a hop multiplies a weight by 1.018.

**2026-12-25, 18:15Z, several lanes at a port with one line in each, Grant's choice: result.**
`research/2026-12-25_one-line-to-a-lane-is-enough-for-one-over-137-and-for-the-electrons-weight-if-some-fifteen-waves-of-each-kind-use-a-port-but-room-at-the-ports-then-no-longer-forces-the-quarks-thirds_result.md`; test note `research/2026-12-25_several-lanes-at-a-port-with-one-line-in-each-do-the-electrons-weight-one-over-137-and-the-quarks-thirds-go-together-and-what-carries-lights-flow-when-a-lane-is-full-definitions-and-tests_prereg.md`.
Six lines: three hold, three fail in one half each. One line to a lane is enough for 1/137 and for the electron's weight at once, for any number of lanes, because the waves that cross carry light's flow and the lines hardly any. It takes some 15 to 17 waves of each kind on each side of a port, not the trial's six. A lane for each depth is out. The quarks' thirds are no longer forced by room: an electron made so has places of its own on a voxel.

**2026-12-25, 18:18Z, corrections to the three steps on exclusion after an independent check (the coordinator's pick).**
`research/2026-12-25_what-an-independent-check-corrects-in-the-three-steps-on-exclusion_note.md`.
The main results and all verdicts stand. Seven sentences do not. The largest: at most one charge on a voxel has to be put in, light gives no reason for voxels to turn, and most of what a closed block of four had seemed to gain comes from short ways round it.

**2026-12-25, 18:22Z, can the vacuum sit at its bias for nothing, as ice water sits at 0 degrees, the coordinator's pick at 17:44Z: test note and result.**
`research/2026-12-25_a-balance-between-phases-holds-the-vacuums-setting-steady-but-at-its-own-value-as-a-voltage-reference-does-so-the-twenty-digits-only-move-and-what-voxels-can-hold-for-nothing-is-the-whole-vacuums-pull-at-nought_result.md`; test note `research/2026-12-25_can-the-vacuum-sit-at-its-bias-for-nothing-as-ice-water-sits-at-0-degrees-what-a-balance-of-phases-holds-what-has-to-be-given-for-it-and-where-the-digits-go-definitions-and-tests_prereg.md`.
Fourteen lines: eleven hold, one of them with a remark, three fail in one clause. A balance of phases holds the store's setting steady over a wide window, but at a value of its own, of the voxel's size. Window times trim is the bias over the voxel's level, squared, for boiling, ice water and three vacua at once: 20 to 22 digits at 3.5e-29 m, 33 to 35 at the Planck length, by a short proof and by numbers. Ice water with the measured strengths holds the bias off; for a small bias with the second vacuum at the level of voxels 3.5e-29 m apart it wants a top quark of 156 GeV and a ripple of 98. What would have to be given is the amount of the bias's square, and nothing known keeps it. A vacuum with a fixed number of voxels and nothing outside holds its pull at nought for nothing (Volovik's idea) and would pay the largest gap in the energy ledger, if a level alike everywhere does not weigh; it clashes with voxels that come and go freely (section 9UA). No support for voxels.

**2026-12-25, 18:52Z, are light's field lines the pointer: test note and result (the coordinator's pick at 17:24Z).**
`research/2026-12-25_an-electrons-own-field-lines-can-do-the-whole-job-of-a-voxels-pointer-and-a-voxel-settles-on-the-minus-by-itself-but-neutrons-and-neutrinos-ask-for-a-line-that-every-piece-of-matter-ends_result.md`; test note `research/2026-12-25_are-lights-field-lines-the-pointer-whole-lines-on-a-voxels-four-ports-what-holds-them-and-whether-a-voxel-settles-on-the-minus-by-itself-definitions-and-tests_prereg.md`.
All eight lines hold, three of them known by hand. An electron's own lines, counted odd or even, are the pointer, and one voxel with its neighbors settles on the minus by itself if two charges on one voxel count minus already. Light's ring currents have to carry the same signs. It is not the whole answer: neutrons and neutrinos exclude their like and end no line of light, and a W ends one and does not. Not supplied: why a crossing reads the lines, a voxel's own rule for two charges, the line that every piece of matter ends, and the endless vacuum.

**2026-12-25, 18:58Z, the vacuum's ideal circuit: test note and result (*Grant's* yes of 17:53Z).**
`research/2026-12-25_one-lossless-voxel-can-be-a-low-pass-for-light-and-a-band-pass-for-the-electron-the-vacuums-ideal-circuit-with-each-parts-corner-and-range-and-an-electrons-tank-in-standard-parts_result.md`; test note `research/2026-12-25_one-voxel-two-filters-low-pass-for-light-and-band-pass-for-the-electron-and-the-range-in-which-each-part-of-the-vacuums-ideal-circuit-holds-definitions-and-tests_prereg.md`.
Fourteen of seventeen lines hold in full, three fail in one clause each. One lossless voxel with four contacts is a low-pass for light and a band-pass for the electron at once, and the two filters are one ladder with its two resonances set apart or not. Each part has a value, a corner, a range and a mark for whether it is put in. An electron's tank in standard parts comes in three versions, and none gives a whole charge. The electron's own tie shifts its top speed by 3 parts in 10^17 at 3.5e-29 m, 75 to 1,200 times more than the measured match allows without a trim. Nothing here pays for the line's own noise. No support for voxels.

**2026-12-25, 19:24Z, what the barrier between the electron's two halves could be, Grant's isolation transformer: result.**
`research/2026-12-25_the-barrier-between-the-electrons-two-halves-can-have-one-thickness-for-electron-muon-tau-and-quarks-if-it-is-an-even-chain-of-stages-and-the-families-mix-in-it-so-it-is-the-row-of-waves-under-another-name_result.md`; test note `research/2026-12-25_what-could-the-barrier-between-the-electrons-two-halves-be-seven-kinds-of-isolation-where-a-barrier-may-lie-and-whether-one-and-the-same-barrier-can-serve-electron-muon-tau-and-quarks-definitions-and-tests_prereg.md`.
Seven lines: three hold, one of them by its letter only; two hold for one sort of barrier and fail for the other; two fail in one part. The barrier is the row of waves under another name, a chain of 13 to 18 isolation stages on each side of a port. If both steps of a stage have one sign the vacuum's trembling takes nothing from it, and one and the same thickness can serve electron, muon, tau and quarks: three families that mix at every stage give the nine weights as an ordinary draw, with two numbers put in, if the right down keeps out of the mixing. Chance at each single voxel can not do it. Equal top speeds stay an input. Corrects the result on several lanes above in two places.

**2026-12-25, 19:28Z, can the vacuum's noise cancel in pairs, and does that tie the electron's top speed to light's, the coordinator's pick at 18:26Z: test note and result.**
`research/2026-12-25_partners-with-opposite-noise-can-pay-most-of-the-twenty-digits-of-the-vacuums-bias-and-colliders-have-not-ruled-them-out-but-on-voxels-they-tie-each-wave-to-its-own-partner-and-not-the-electrons-top-speed-to-lights_result.md`; test note `research/2026-12-25_can-every-wave-have-a-partner-whose-noise-has-the-other-sign-what-colliders-leave-of-that-and-does-it-tie-the-electrons-top-speed-to-lights-on-voxels-definitions-and-tests_prereg.md`.
Fourteen lines: twelve hold, two of them with a remark, two fail in one clause. The rule that gives every wave a partner with the opposite noise (supersymmetry in print) is exact on two joined voxels solved whole, for hops in the ratio 0.5, 1 and 2, because a net keeps only the part of the rule with the energy, and that has no speed in it. On four ports an exact pair loads light's capacitor by 0.0253 of the charge squared for each neper and its coil by nothing, so light would fall behind by 2.8 to 3.0 per cent down to 1 TeV (4.5 to 4.6 from the Planck length); with light's own coil in the rule by about twice as much, because a net has as many left-wound points as right-wound ones (added after). In a smooth vacuum movement is part of the rule and ties the speeds (published). For the bias at 174 GeV the rule pays 17 to 19 of the 20 digits with partners that colliders still allow; the plain form wants them near 14 TeV and misses the mark of 1 in 1,000, forms with more numbers meet it. The whole vacuum's level stays 59 to 63 digits too high, paid by nobody. Four ways to a small bias are now worked, by hand, shield, balance and cancel, and none gets it out of the make of a voxel. No support for voxels.

**2026-12-25, 19:52Z, each voxel one material at one potential, as a cell of foam: test note and result (the coordinator's pick at 18:56Z, from *Grant's* words of the same minute).**
`research/2026-12-25_light-runs-free-through-voxels-at-one-potential-each-if-every-wall-is-as-thick-as-a-share-of-its-spacing-and-the-cells-lock-and-mirror-it-once-a-voxels-couplings-together-pass-the-cost-of-one-charge_result.md`; test note `research/2026-12-25_if-each-voxel-is-one-material-at-one-potential-as-a-cell-of-foam-does-light-still-run-free-at-377-ohms-or-do-the-cells-lock-in-step-and-mirror-it-and-what-decides-definitions-and-tests_prereg.md`.
Eight of twelve lines hold in full, four fail in one clause each. With nothing inside a voxel both halves of light sit in the walls, and light runs free at one speed on foams with order and without. The ohms are the same everywhere if each wall is as thick as a fixed share of the distance between its two voxels' middles. The cells go into step, and mirror light, once a voxel's couplings together pass the cost of one charge on it, 1.8 times 1/137 of hbar c over the spacing. Plain charges that cross as freely as electrons would be 400 to 850 times over, so 377 ohms is not what keeps light free: electrons that share no place are, or walls that hold such charge back. Nothing here says why 377 or 1/137, what a wall is made of, what holds it open, or where an electron's two halves sit. No support for voxels.

**2026-12-25, 20:15Z, the line that neutrons and neutrinos end: test note and result (the coordinator's pick at 18:53Z).**
`research/2026-12-25_the-line-that-neutrons-and-neutrinos-end-is-there-already-every-quark-electron-and-neutrino-is-one-loose-end-and-the-vacuum-may-let-go-of-lines-in-even-numbers-only_result.md`; test note `research/2026-12-25_is-there-a-line-that-neutrons-and-neutrinos-end-as-well-the-strands-lines-counted-odd-or-even-what-the-vacuum-may-be-filled-with-how-firmly-it-is-held-and-what-should-have-been-seen-definitions-and-tests_prereg.md`.
Five of eight lines hold, three fail in part. If a contact has four strands, every quark, electron and neutrino is one loose end, and all lines together, counted odd or even, are a line that every piece of matter ends. The vacuum may let go of lines in even numbers only. Not supplied: the strands, the filling, why a crossing reads the lines, and why the strands' ring currents carry the rule. With it a correction after an independent check: a voxel does not settle on the minus by itself, neither with a pointer nor with lines, if its crossings know enough. A vacuum that is free in all of its signs never does.

**2026-12-25, 20:55Z, what makes the electron's two unseen partner waves heavy, a node on every voxel: result.**
`research/2026-12-25_a-strong-node-on-every-voxel-holds-the-electrons-two-unseen-partner-waves-up-only-where-neighboring-nodes-fall-in-step-which-shorts-out-color-or-the-weak-force-and-past-that-they-are-light-again-one-wave-further-in_result.md`; test note `research/2026-12-25_can-a-strong-node-on-every-voxel-hold-the-electrons-two-unseen-partner-waves-up-without-falling-in-step-from-voxel-to-voxel-and-would-it-end-the-proton-definitions-and-tests_prereg.md`.
Seven lines: two hold; two hold in the full recipe and fail in part in its short form; three fail in one part. A plain node that holds a family makes the two waves heavy only where the pointers of neighboring nodes fall in step, and that shorts out color or the weak force. Weaker it does nothing, and stronger the two are weightless again, one place further in. A strip of one per cent or less in the strength is left, and only a run could look into it. The proton no longer speaks against a node, because the electron's own barrier keeps it out. What makes the two waves heavy stays open, and with it all that the barrier explains.

**2026-12-25, 21:06Z, do three voxels round a seam make a Möbius gear, and is a voxel's facing a ball rotor: test note and result (*Grant's* questions of 20:01Z and 20:07Z, cut up by the coordinator).**
`research/2026-12-25_a-seam-of-three-voxels-is-a-mobius-strip-with-two-hands-that-rocks-and-does-not-turn-a-whole-foam-has-no-three-phase-order-a-ball-rotor-jams-at-every-corner-and-the-electrons-own-twist-is-half-a-turn-at-every-wall_result.md`; test note `research/2026-12-25_do-three-voxels-round-a-seam-of-foam-make-a-mobius-gear-three-walls-that-each-ask-for-half-a-turn-its-two-hands-a-corner-a-whole-foam-the-ring-of-1994-and-a-vacuum-full-of-them-definitions-and-tests_prereg.md`.
Fifteen of seventeen lines hold, two fail in one clause each. Three walls that each ask for half a turn leave a seam two hands, as in the ring of three crystals that the lab built in 1994. At the size of a voxel, and without loss, a seam keeps neither: it rocks between them, for nothing and both ways alike, so it is no gear. A whole foam has no three-phase order beyond chance. Hands of electric charge's phase that stood still would throw electrons off their way by at least sixteen powers of ten too much; hands that flicker can not be seen. The hands are not the electron's halves. Its own twist is at every wall: each wall turns each half by half a turn, one each way. A voxel that rolls on its neighbors jams at every corner. That a wall asks for half a turn is put in, and nothing pays for it. No support for voxels.

**2026-12-25, 21:24Z, one voxel port in the language of a drive and in biquaternions: test note and result (*Grant's* "I feel like we need to combine biquarternions and our motor view" of 20:49Z and the question of 20:51Z; the dictionary that was checked is the coordinator's).**
`research/2026-12-25_one-voxel-port-holds-two-motors-unrolled-into-lines-their-saliency-is-the-electrons-weight-speed-is-an-ideal-transformer-between-out-and-in-and-clarkes-zero-part-is-the-scalar-only-with-four-ports_result.md`; test note `research/2026-12-25_one-voxel-port-in-the-language-of-a-drive-and-in-biquaternions-which-rows-of-the-dictionary-are-exact-which-only-alike-and-which-wrong-definitions-and-tests_prereg.md`.
Seventeen of eighteen lines hold, one fails in one clause. Most are identities. The motor form and the biquaternion form of one electron are one equation, light's potentials included. At a port it is two motors, each unrolled into a line. Saliency is the weight, light's potential turns Park's angle, and speed is an ideal transformer between what runs out and what runs in, which slip has to first order. The weight comes from both halves alike, and once the electron moves each changes the opposite way. Clarke's zero part is the scalar with four ports and not with three phases. Color, the weak force, gravity, a second electron and every size stay outside. Known physics in other words, and no support for voxels.

**2026-12-25, 21:37Z, an electron's speed as a power factor: test note and result (*Grant's* "power factor in otherwords" of 21:26Z).**
`research/2026-12-25_one-voxel-port-holds-two-motors-unrolled-into-lines-their-saliency-is-the-electrons-weight-speed-is-an-ideal-transformer-between-out-and-in-and-clarkes-zero-part-is-the-scalar-only-with-four-ports_result.md`, section 11; test note `research/2026-12-25_is-an-electrons-speed-a-power-factor-the-power-triangle-its-reactive-part-and-where-the-likeness-ends-definitions-and-tests_prereg.md`.
All eight lines hold, six of them identities. Energy is the apparent power, momentum times $c$ the real one, weight the reactive one, and the factor is $v/c$. One axis of the wave sloshes between the halves twice a beat, both together are steady, as in a balanced machine. Weights do not add up as vars on a grid do; they add up as a forward and a backward wave on one line do. Known physics in other words, and no support for voxels.

**2026-12-25, 21:54Z, two ends at once in a foam: test note and result (the coordinator's "foam" of 18:53Z; the question is my own pick).**
`research/2026-12-25_a-lines-end-beside-its-partner-lines-end-has-half-a-unit-and-excludes-its-like-from-one-count-and-our-rule-for-lines-follows-but-that-vacuum-costs-too-much-and-an-uneven-foam-must-not-stand-still_result.md`; test note `research/2026-12-25_can-half-a-unit-and-exclusion-come-from-two-ends-at-once-in-a-foam-a-lines-end-beside-its-partner-lines-end-what-fills-the-vacuum-a-gyrator-at-each-corner-and-an-uneven-foam-definitions-and-tests_prereg.md`.
Four of eight lines hold, four fail in part. A line's end beside an end of its partner line has half a unit of turning where a corner is even, and excludes its like on any foam, both from one count. If pairs of them fill the vacuum, the rule for lines and what went with it follow as one, and new voxels need nothing set on them. Not supplied: why the vacuum should be filled that way, since plain parts would not choose it (at least 56 hops a pair); a light electron; and four strands. An uneven foam that stands still is out if a half unit hangs on the four voxels of a corner.

**2026-12-25, 22:04Z, the foam as an ideal circuit, its control view, and what holds the gap of a wall: three test notes and results (the coordinator's picks, from *Grant's* questions of 20:14Z, 20:15Z, 20:30Z to 20:32Z and 21:03Z).**
`research/2026-12-25_version-2-of-the-vacuums-ideal-circuit-a-foam-with-a-capacitor-in-each-wall-and-a-coil-round-each-seam-carries-all-known-light-but-a-magnetic-bearing-can-not-hold-its-gaps-and-lights-own-noise-makes-them-unlike_result.md`, `research/2026-12-25_a-control-view-of-the-foam-circuit-a-voxel-is-a-lossless-virtual-neutral-that-tells-all-on-from-all-off-the-electrons-tie-echoes-like-a-motors-saliency-and-lights-loop-has-no-damping-and-no-lag_result.md`, `research/2026-12-25_the-preference-that-makes-neighbors-opposite-shuts-the-walls-it-likes-with-the-vacuums-noise-it-can-hold-all-gaps-but-only-for-voxels-too-thick-for-a-clean-electron-and-at-two-unlike-gaps-that-slow-light_result.md`; test notes `research/2026-12-25_the-ideal-circuit-version-2-a-foam-of-voxels-wall-as-capacitor-seam-as-coil-and-can-trapped-flux-against-charge-hold-a-walls-gap-open-definitions-and-tests_prereg.md`, `research/2026-12-25_a-control-view-of-the-foam-circuit-one-shunt-in-the-common-return-the-echo-at-standstill-the-voxel-as-virtual-neutral-and-three-neutrals-apart-definitions-and-tests_prereg.md`, `research/2026-12-25_can-the-preference-that-makes-neighbors-opposite-also-hold-a-walls-gap-open-one-coupling-for-the-pattern-and-the-gap-and-would-gaps-held-so-slow-light-definitions-and-tests_prereg.md`.
Eight of eleven, six of eight and seven of twelve lines hold in full; all others fail in one clause or number each. A capacitor in each wall and a coil round each seam carry all known light. A voxel is a virtual neutral without loss, and the electron's tie echoes like a motor's saliency. Three holders for the gap of a wall were tried: trapped flux against charge, light's own noise, and the preference for opposite neighbors. None does. The last can with the help of the vacuum's noise, but only between voxels too thick for a clean electron, and light slows. A holder has to be blind to plus and minus. Section 9YB is corrected in six points after an independent check. Nothing here says why 377 ohms or 1/137, what a wall is made of, or what holds it open. No support for voxels.

**2026-12-25, 22:20Z, one small block of voxels stepped in time with the port rule: test note and result (a run apart from the engine, on *Grant's* "yes run the sim" of 21:41Z).**
`research/2026-12-25_one-small-block-of-voxels-stepped-in-time-carries-an-electron-and-light-and-keeps-its-books-and-along-a-contact-the-electron-runs-four-per-cent-slow_result.md`; test note `research/2026-12-25_one-small-block-of-voxels-stepped-in-time-with-the-port-rule-an-electron-at-rest-one-that-is-pushed-and-light-beside-it-definitions-and-tests_prereg.md`.
Five of nine lines hold, three fail in one clause each, one fails as foreseen. The block carries one electron and light at once and keeps its books to 0.05 keV in 498. At rest the electron stands still. Pushed along an axis of the net to 0.86 of light's speed it keeps Einstein's law to 0.2 per cent and its weight, the reactive part, stays put. Light goes through it and stays ahead. Along a contact it runs 4.4 per cent slow, 1.4 with voxels half as large. Light's speed on the contacts was set by hand once, and with it the slide that comes from the spin is still a fifth short. Known physics went in through the rule, and no support for voxels.

**2026-12-25, 23:03Z, the trembling foam: test note and result (the coordinator's pick of 21:55Z).**
`research/2026-12-25_an-uneven-foam-may-not-stand-still-nor-sway-in-place-nor-be-shaken-by-chance-it-has-to-be-quiet-and-turn-its-pattern-over-2e32-times-a-second-or-lie-in-good-order-and-have-no-hand_result.md`; test note `research/2026-12-25_how-strongly-or-how-fast-does-a-foam-have-to-tremble-so-that-a-spin-stays-whole-what-may-stand-still-what-may-change-by-chance-and-how-slow-its-own-motions-may-be-definitions-and-tests_prereg.md`.
Five of seven lines hold, two fail in part. If the half unit of an electron or a quark hangs on the four voxels of a corner, at most 3 parts in $10^{16}$ of its split may stand still at the Planck length and 3 parts in $10^{15}$ may change by chance, at any pace. The foam's own motions have to turn it over at least $2.3\times10^{32}$ times a second. So the foam is a quiet liquid or in good order, and has no hand. The last step's life of a nuclear spin is corrected. Un-audited. No derivation of this program changes its status by it.

**2026-12-25, 23:03Z, whether anything hides the electron's two leftover halves without breaking what we measure: result.**
`research/2026-12-25_nothing-known-hides-the-electrons-two-leftover-halves-for-free-an-offset-in-the-grip-frees-color-and-loses-the-weight-and-rotors-that-turn-freely-keep-it-but-the-vacuum-locks-them-more-than-100-times-too-hard_result.md`; test note `research/2026-12-25_does-anything-hide-the-electrons-two-leftover-halves-without-breaking-what-we-measure-offsets-between-neighbors-a-balanced-set-of-three-pointers-that-turn-freely-and-the-far-side-definitions-and-tests_prereg.md`.
Twelve lines: eight hold, two fail in part, two fail. Weightless leftovers are out, near or far, because a lumped inside lets every field through. A phase offset inside the grip frees the forces and loses the weight. Three offsets in balance trap the leftovers along seams. One rotor for some thousand voxels, turning freely, keeps them heavy with every force free, but the vacuum's own filled levels lock such rotors some 150 times too hard. The vacuum would need a large, slow rotor without cogging, and nothing on this branch gives one.

**2026-12-25, 23:04Z, a grid of Josephson junction loops beside the voxel circuit (*Grant's* question of 22:35Z, cut by the coordinator).**
`research/2026-12-25_a-grid-of-junction-loops-matches-the-part-of-a-voxel-that-carries-light-once-its-coils-sit-round-the-seams-light-stops-near-equal-coil-and-capacitor-energy-and-the-vacuum-sits-80-to-280-times-above-that-on-every-net-worked_result.md`; test note `research/2026-12-25_a-grid-of-josephson-junction-loops-beside-the-voxel-circuit-what-matches-part-by-part-at-what-ratio-of-coil-to-capacitor-energy-such-a-grid-stops-carrying-light-and-which-strain-moves-a-voxel-there-definitions-and-tests_prereg.md`.
Six of ten lines hold in full; four fail in one number or clause each. Every piece of the circuit that carries light has a counterpart in a chip of junctions, but a plain grid has its coil across each wall, where it locks neighbors and mirrors light, and the voxel circuit has it round each seam. On six nets the vacuum sits 82 to 280 times above the point where light's lines tie up, 9 to 17 in ohms, and neither a level, a tide nor a stretch brings a voxel there. The rule for the lock meets the lab's films. Nothing here says why 68, what holds a gap, or anything of the electron. No support for voxels.

**2026-12-25, 23:35Z, exclusion as what holds the gap of a wall (*Grant's* "spin/minus/plus?" of 22:03Z, read so by the coordinator).**
`research/2026-12-25_exclusion-can-hold-two-voxels-apart-as-full-shells-do-in-solid-neon-and-is-blind-to-plus-and-minus-but-each-voxel-then-needs-charges-of-its-own-that-nothing-known-holds-in-and-the-known-waves-would-need-four-unlike-states_result.md`; test note `research/2026-12-25_can-exclusion-keep-two-voxels-apart-whole-voxels-their-own-charges-or-the-filled-waves-in-the-wall-how-many-states-neighbors-need-and-where-it-gives-way-definitions-and-tests_prereg.md`.
Eight of fourteen lines hold in full, five fail in a number or a clause, and one fails in its main clause. Full shells of charge in each voxel push neighbors apart where their tails meet in the wall, and do not see plus and minus. It takes 14 charges at the least for a gap of a third of the spacing and 3,300 for a tenth. Deep charges pull instead, those with two halves by their filled levels under zero, which the test note had left out. The charges press their own walls outward, so something has to hold them in, and nothing known does or pays for them. The known particles' waves push only between voxels that differ. Four states would fill Kelvin's foam, and spin with sign makes four, but that a spin turns the waves back so is not shown. No support for voxels.

**2026-12-25, 23:36Z, the same electron and light on voxels without a pattern: test note and result (a run apart from the engine, on *Grant's* "yes, rerun" of 22:38Z).**
`research/2026-12-25_on-voxels-without-a-pattern-the-same-electron-runs-true-and-equally-far-in-every-direction-but-the-slowness-stays-and-is-the-same-every-way_result.md`; test note `research/2026-12-25_the-same-electron-and-light-stepped-on-voxels-without-a-pattern-does-it-still-run-true-and-does-the-miss-along-a-contact-go-definitions-and-tests_prereg.md`.
Seven of nine lines hold, two fail in one clause each. On 360,448 bubbles thrown at random one push takes the electron equally far in three directions, to 0.01 per cent, where neat rows had 3.0 per cent between two. It is some 5 per cent slower than Einstein's law in all of them, 2.3 with voxels 0.7 times as wide. At rest it stays put, light stays ahead, 0.2 per cent at most goes astray, and the books close to 0.12 keV in 487. So giving up the pattern cures the direction and makes no room for larger voxels. Known physics went in through the rule, and no support for voxels.

**2026-12-25, 23:52Z, what a large rotor without cogging takes: result.**
`research/2026-12-25_a-large-rotor-without-cogging-takes-two-rules-put-in-by-hand-levels-at-one-energy-and-waves-carried-along-since-the-turning-itself-locks-slow-rotors-and-their-own-waves-make-them-slow_result.md`; test note `research/2026-12-25_what-would-a-large-rotor-without-cogging-take-the-pull-at-rest-and-the-pull-in-turning-levels-at-one-energy-partners-and-waves-that-follow-by-themselves-definitions-and-tests_prereg.md`.
Eight lines: two hold, six fail, five of them because it is harder than said. The one thing on paper that would hide the electron's two leftover halves takes two rules put in by hand. All filled levels at one energy, for which each voxel has to reach 12,000 to 15,000 others directly. And waves that a turning rotor carries along, since the turning itself locks slow rotors, 110 times too hard at half the weight and 14 times more in the row behind an electron. Their own waves make such rotors so slow that the pull at rest is some 1,100 times too strong in that row, and not 150 as section 9DR said.

**2026-12-26, 00:12Z, the half unit in a line with two alike wires: test note and result (the coordinator's pick of 23:04Z of the 25th).**
`research/2026-12-26_a-line-with-two-alike-wires-gives-an-end-half-a-unit-and-exclusion-from-one-count-and-no-uneven-foam-parts-its-two-states-but-the-filling-is-put-in-and-dear-and-a-still-foam-stays-out-for-fast-things_result.md`; test note `research/2026-12-25_does-the-half-unit-sit-in-a-line-with-two-wires-that-a-film-run-backwards-swaps-does-the-minus-then-come-free-how-far-does-the-flat-rule-go-in-3d-and-which-filling-would-a-foam-take-definitions-and-tests_prereg.md`.
Five of seven lines hold, one fails, one fails in part. An end of such a line has its two spin states in its two wires. It excludes its like from the same count, with no minus put in, and no uneven foam parts the two. The vacuum has to be filled with foursomes and pairs for it, which is put in and paid by nobody known. A foam leans to the right kind by 2 to 58 parts in 100. Un-audited. No derivation of this program changes its status by it.

**2026-12-26, 00:23Z, the lone electron of a Josephson junction beside our two halves: result (on *Grant's* "perfect, let's explore that" of 22:36Z on the 25th).**
`research/2026-12-26_a-half-turn-holds-the-electrons-two-halves-inside-a-port-and-not-between-voxels-the-turn-is-the-vacuums-in-every-voxel-and-the-second-place-is-the-rows-other-end_result.md`; test note `research/2026-12-25_is-the-electron-trapped-in-a-josephson-junction-the-same-thing-as-ours-whose-half-turn-is-it-and-where-is-the-second-place-it-leaks-to-definitions-and-tests_prereg.md`.
Twelve of thirteen lines hold, one fails in its second clause, four more were taken back. Inside a port each half of the electron is what a half turn holds, as in a junction; the half turn is the vacuum's and sits at both ends of the row of waves in every voxel. Between voxels the likeness fails, since speed across a wall and hand are one number. Half turns come in twos, so the cut that the weak force asks for leaves two partners that nobody has seen. The row and its steps are put in. Un-audited, mostly known physics met again, and no support for voxels. No derivation of this program changes its status by it.

**2026-12-26, 00:51Z, can a voxel tell its own next beat from a neighbor: result (the coordinator's pick).**
`research/2026-12-26_a-voxel-that-lasts-can-tell-its-own-next-beat-from-a-neighbor-three-nets-in-good-order-can-not-and-one-of-them-pays-two-debts-of-three-and-spoils-gravitys-waves-and-what-makes-a-space-is-the-mark-that-spoils-one-top-speed_result.md`; test note `research/2026-12-26_can-a-voxel-tell-its-own-next-beat-from-a-neighbor-a-netlist-with-no-clock-wire-which-nets-and-foams-have-that-exactly-what-gives-it-away-if-voxels-last-and-three-debts-on-one-table-definitions-and-tests_prereg.md`.
Thirteen lines: eleven hold whole, two fail in one part each. If voxels last, they can tell, from their count and from who touches whom. Three nets in good order can not, with 8, 20 and 24 neighbors in space and time. The one with 24 pays for one top speed and for the third harmonic, and gives gravity's waves a weight that is not seen. A foam that only reflects is out, light at a half and an electron's halves at a third of the lines' speed. So one top speed stays a named input and the third harmonic stays marked as out. Un-audited, and no support for voxels. No derivation of this program changes its status by it.

**2026-12-26, 01:25Z, would a port build the electron's row of waves by itself: result (the coordinator's pick, after *Grant's* "vacuum, or emergent from the voxels to the bonds/junctions?" of 22:39Z on the 25th).**
`research/2026-12-26_a-port-can-allow-28-stages-but-not-choose-them-the-strong-and-weak-steps-settle-by-themselves-once-voxels-are-joined-if-something-pulls-hard-enough-and-no-ending-for-the-electron-alone-is-free-of-partners_result.md`; test note `research/2026-12-26_would-a-port-build-the-electrons-row-of-waves-by-itself-what-sets-the-28-stages-do-filled-levels-choose-the-strong-and-the-weak-step-and-is-there-an-ending-that-leaves-no-partner-wave-definitions-and-tests_prereg.md`.
Twelve of sixteen lines hold, three in part, one fails on the harmless side. The strong and the weak step of the row settle by themselves if each step answers to its own traffic, from a pull of 2.19 beats on and only where voxels are joined; no known force pulls like that. The number of stages is not chosen by anything in the port and has to be the same in every voxel. Of seven ways to end the row none leaves the electron alone without a partner wave, and the one that takes a whole family, the node of section 9DQ, does not come free either (*corrected*). Mean reckoning on a cubic net, un-audited, and no support for voxels. No derivation of this program changes its status by it.

**2026-12-26, 01:43Z, what fills the vacuum for an electron's spin, and who pays: test note and result (the coordinator's pick of 00:14Z).**
`research/2026-12-26_on-loose-wires-with-a-gyrator-at-each-corner-the-right-fillings-are-the-cheapest-but-nothing-holds-a-foursome-together-and-an-end-is-then-too-slow-and-neither-strands-nor-wires-are-the-electrons-two-halves_result.md`; test note `research/2026-12-26_what-would-fill-the-vacuum-by-itself-so-that-an-electron-gets-its-spin-from-two-wires-loose-wires-and-a-gyrator-at-each-corner-and-are-two-of-the-four-strands-its-two-halves-definitions-and-tests_prereg.md`.
Of eight lines three hold in full, one but for its last words, in one a number is wrong, and in three the numbers hold but not what was concluded. On two wires some 32 times as loose as the strands, with a gyrator at each corner, the right fillings are the cheapest of all. But nothing holds a foursome together, and so cheap an end runs far too slowly for an electron. Neither strands nor wires are the electron's halves: only phases tell left from right. Un-audited. No derivation of this program changes its status by it.

**2026-12-26, 02:08Z, what holds a voxel in its place and at its size: result (the coordinator's pick, with *Grant's* lead).**
`research/2026-12-26_what-is-known-to-push-on-a-voxel-makes-a-bowl-with-a-rim-and-no-floor-place-need-not-be-held-but-size-must-and-a-voxel-would-have-to-bring-waves-of-its-own-about-one-for-each-electron-like-wave_result.md`; test note `research/2026-12-26_what-holds-a-voxel-in-its-place-and-at-its-size-one-table-of-every-push-and-pull-what-held-means-if-voxels-swap-the-ways-out-at-the-bottom-and-what-a-voxel-would-have-to-bring-definitions-and-tests_prereg.md`.
Thirteen lines: five hold whole, six fail in a number or a clause, two in the main. What is known to push on a voxel makes a bowl with a rim of 20 to 60 beats and no floor. Place need not be held, size must be. The electron's row of waves asks for 17 to 42 times the known hold. Waves shut in a voxel would hold it, 15 to 30 for the known kinds, if the halves are tied by wall area. Nobody known supplies them. No support for voxels. No derivation of this program changes its status by it. **Corrected 2026-12-26, 06:21Z, after an independent check:** three lines hold whole. In a large foam the known waves bear 11 to 25 electron-like ones where 24 are known, so there is no bowl but for a hair at the loosest tie, and the row asks for 27 to 59 times the known hold. That there is no floor hangs on a full place for every wave in every voxel, however tiny. If each wall stays halfway between two middles the known 24 are held at five ties of six. Own waves would have to be 27 to 44 at least, and 1,224 for the row.

**2026-12-26, 02:25Z, can the electron's row of waves snap into strong and weak steps: result (the coordinator's pick, not *Grant's*).**
`research/2026-12-26_the-electrons-row-can-not-snap-by-sliding-since-its-own-ties-hold-the-coils-in-line-a-core-that-leans-between-them-can-but-it-has-to-be-heavy-and-nothing-known-stops-it_result.md`; test note `research/2026-12-26_can-the-electrons-row-of-waves-snap-into-strong-and-weak-steps-what-holds-its-coils-in-line-which-pattern-comes-first-does-the-cut-survive-and-what-is-the-stop-definitions-and-tests_prereg.md`.
Eight of ten lines hold, two in part. Coils that slide do not snap, since the own ties of each place hold the two combs in line. A core that leans between fixed coils would, and one per cent on its stop then moves the electron's weight by 12 to 13 per cent only. But it has to be heavy, nothing known stops it where it should, and the partner waves at the cut stay. Mean reckoning on a cubic net, un-audited, and no support for voxels. No derivation of this program changes its status by it.

**2026-12-26, 02:51Z, the electron with two wires in a magnetic field, in light's grip and pushed: test note and result (the coordinator's pick of 01:44Z).**
`research/2026-12-26_once-light-the-end-of-a-line-with-two-wires-has-an-electrons-magnet-and-weighs-the-same-pushed-as-at-rest-and-light-grips-its-halves-alike-but-the-foam-must-have-no-hand-and-the-two-wires-must-be-exactly-alike_result.md`; test note `research/2026-12-26_is-the-electron-with-two-wires-an-electron-in-its-magnet-in-lights-grip-on-its-two-halves-and-in-its-weight-when-pushed-on-foams-in-good-order-without-order-and-with-a-hand-definitions-and-tests_prereg.md`.
Of eight lines six hold, one fails in a single number, and one in part. Once it is light the end has $g=2$ and weighs the same pushed as at rest, with nothing put in for either, and light grips both halves alike. Any light thing of its form does as much. The foam may have no hand, and the two wires have to be exactly alike, or their difference is weight. Un-audited. No derivation of this program changes its status by it.
