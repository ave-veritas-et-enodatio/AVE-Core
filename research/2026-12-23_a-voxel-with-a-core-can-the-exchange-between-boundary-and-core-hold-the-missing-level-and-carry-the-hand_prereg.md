# A voxel with a core: can the exchange between boundary and core hold the missing level, and can it carry the hand — the tests, fixed before any is worked

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. A test note. Hypothesis
level. Nothing here is a ruling. Paper only: static arithmetic, wave vectors and
frequencies of fixed matrices, one static sum over a net. No run, no engine, no edit to
any existing file.

**Tags.** Kind: bookkeeping on what a core keeps fixed (A1, A2, A4), one static response
of a net (A3), and waves of touching spheres with a handed contact (H1 to H5). Where:
bulk for A1 to A4; the single contact and then the bulk wave for H1 to H5. How fast:
static for A; long waves, far below the grain's own frequency, for H. How strong: small
signal throughout. Depends on our net: A1, A2 and A4 no; A3 is worked on srs and the law
is any net's; H1 to H5 are worked on five nets so that the answer can be read off.

**Labels.** *Grant*: his words. *Carried*: taken from a finished note on this branch,
in the Sources list. *By head*: reasoned before this note was fixed and declared in
section 5. *Standard*: textbook physics. *Mine*: my choice or reading, un-audited.

## 1. His words

Typed, 2026-12-23:

- 18:20Z: "I meant that photons on such ride the surface of the voxels, or add
  constructive interference losslessly to the surface waves of the voxels, so it rights
  the boundaries, not some interstitial space." ("rights" is read as "rides".)
- 18:21Z: "And is the transconduction of energy from the boundary to the core, but the
  missing level/force?" ("transconduction" is read as transduction.)
- 18:21Z: "And this is also where we are saying chirality might’ve? That the
  transconduction has a preferred curl?"
- 18:22Z, to the offer of a paper step on the core with the curl in its definition:
  "Yes let’s proceed with that, let’s update the tracker/one pager first and commit
  then dig in"

The single living document was brought up to date and committed first, as he asked.
"The missing level" is the finding of the step before this one: the pull on each
contact has to be the same at any spacing, and its level is an input (Sources 2).

## 2. What he was answered, and what is already known about it

He was answered before any of it was checked. Point by point, by head and from
finished notes:

| He was answered | Check |
|---|---|
| Every step so far treated a voxel as a ball with nothing inside | Nearly. No step has given a voxel an interior store. Two steps gave each sphere a number of its own, and the first of them found that a sphere's own number tied to its contacts' numbers gives light a rest frequency when the spheres are in step (Sources 4). A core has to avoid that. |
| A core is a reservoir, and a reservoir can hold a level steady | A reservoir holds steady whatever it is a reservoir of. Which quantity it holds decides everything (A1). And it holds it steady only if it is sealed from whatever changes as the net grows (A4). |
| A core at fixed pressure gives a pull per area and two thirds of the slowing; it works only if each contact patch keeps a fixed size | *Carried*: right, row 7 of the delay-law table (Sources 1). A fixed patch brings in a second length. |
| The exchange must return what it takes or every pattern decays | *Standard*. Section 6 gives the size this has to reach. His own words say "losslessly". |
| Volume 9's transducer was ruled a dictionary | It was this branch's reading of Volume 9, and Volume 9 says so itself (Sources 6). It was not a ruling of his. |
| Unless the core's level follows from something else it only moves the number | *By head*: right, and dimension counting says how (section 6). |
| The hand in the branch's result is in the net; a hand in each voxel's exchange would not depend on the net and would be the same in every direction | First part *carried* (Sources 5). Second part is H2, H4 and H5 below. |
| It would hide from light, since light rides the surfaces and never enters the core | Not shown, and not testable yet. Whether light meets the curl depends on what the number on a contact physically is, which is an open debt. On his own picture the exchange supplies the pull that light's delay depends on, so light is tied to the core at least steadily. |
| That is the shape of a force that acts on one hand and only up close | H4 tests how it fades. A fade by a power of grain over wavelength is not a range. The weak force has a range, about $2.5\times10^{-18}$ m (*from memory*), which is at least $5\times10^{9}$ grains. |

## 3. The setting (assumptions, fixed here)

**The voxel.** A boundary and a core. Everything here is far below the boundary's own
least frequency, which is at the grain's level, so the boundary acts as one lumped
element with one port at each contact (*standard* for a resonator below its first
resonance).

**The level (A1 to A4).** Equal spheres with spacing $d$ and $z$ contacts each. Each
contact carries a pull $F$. Each voxel has a core whose energy $E(d)$ depends on its
size. The four put-ins of the delay-law note are kept: the ring stiffness is a fixed
number times the contact's energy scale; the action is kept; a pattern's rest energy
goes as the ring stiffness; laboratory lengths follow the count of spheres (Sources 1).

**The hand (H1 to H5).** *Mine.* "The transduction has a preferred curl" is read as: at
each contact, the squeeze along the contact is tied to the twist about the contact's
line, in one sense. As an energy on each contact:

$$E_c = \tfrac12 k_n\,\delta_n^2 + \tfrac12 k_w\,\delta_w^2 + K\,\delta_n\,\delta_w$$

with $\delta_n$ the closing of the two centres along the contact, $\delta_w$ the
difference of the two spheres' turns about it, and $K$ a number that changes sign in a
mirror. Slide and roll are resisted as in the earlier steps. Centres are free. Units:
$d = 1$, sphere mass 1, $k_n = 1$.

Why this reading. Energy enters a voxel at its contacts. On a sphere, a pattern of
inward flow $u$ and a surface flow $v$ can be tied with one sense only through
$\int u\,(\mathbf n\cdot\mathrm{curl}\,v)\,dA$, and the part of that which turns the sphere
as a whole, about a contact's line, is the twist about that contact (*standard*). An
exchange that is even over the whole surface drives no circulation at all, since the
circulation about the outward normal sums to zero over a closed surface (Stokes's
theorem). H1 is the lumped form of that.

**A choice stated.** The tie is taken as an energy term, so it gives back what it takes
and looks the same run backwards in time. The other kind of preferred curl, a one-way
circulator, does not look the same run backwards. The weak force's hand is of the first
kind to a first approximation (*standard*), so that is the one worked.

**What is not modelled.** The inside of the core. Light. Any pattern. The step asks
what an exchange has to do, not what it is made of.

## 4. The tests

- A1: "A1 the pull (bookkeeping, carried from the delay law): a store whose energy goes as the n-th power of the spacing, with the action kept, gives light (1+n)/(2n) of its measured slowing per 2U. Of five readings of what a core keeps (pressure on a patch that scales with the sphere, n=3; an energy per area of surface, n=2; pressure on a patch of fixed size or an energy per length, n=1; a wave of kept action in a cavity, n=-1; a fixed energy, n=0), only n=1 is within 1 part in 1,000 of 1. The figures are 0.6667, 0.75, 1, 0 and no weight."
- A2: "A2 rest at every size (identity): with z/2 links of fixed pull F per voxel and a core of energy E(d), a voxel is at rest where E'(d) = -zF/2, and its stiffness against an even change of size is d^2 E''(d). A cavity wave, E = A/d, has one rest size with stiffness +zFd. An outward pressure on the whole sphere has one rest size with stiffness -zFd, so it does not hold. Only a core whose energy falls in proportion to the size, at the rate zF/2, is at rest at every size, with stiffness zero."
- A3: "A3 a rest size screens the closing: on srs, a closing s with energy (k0/2) s^2 on each voxel and (B/2)(difference)^2 on each contact, driven at one voxel by a unit source, has a response whose mean over the voxels within 0.5 d of the distance R is within 10 per cent of exp(-R/L)/(4 pi A R), with L = d sqrt(B/(2 k0)) and A = B/(4 sqrt2 d), at R = 2L and R = 3L, for k0/B = 0.01 and for k0/B = 0.001."
- A4: "A4 steadiness (bookkeeping, carried from the step on what sets the level): a core whose level goes as the p-th power of the mean density of matter or of the energy of the background radiation changes at the rate 3pH or 4pH. Against the steadiness of gravity's strength, 2.42e-14 per year at 2 sigma, with H = 6.89e-11 per year, p must be under 1.2e-4 for matter and under 8.8e-5 for radiation."
- H1: "H1 an even exchange drives no turn (bookkeeping): at every sphere of fcc, bcc, sc, diamond and srs the unit vectors along its contacts sum to zero within 1e-12, so an equal squeeze on all of a sphere's contacts gives no net drive to its turning, whatever K."
- H2: "H2 freely sliding spheres, the turn is total and the same everywhere: with slide and roll stiffness zero, twist stiffness 0.3, turning inertia 0.1 and K = 0.2, on each of fcc, bcc, sc, diamond and srs, at 20 random wave vectors, every motion with a squared frequency above 1e-8 has each sphere's turn equal to a times its shift, vector for vector, within 1e-7 of the shift's size, where a is one of the two roots of 0.02 a^2 - 0.2 a - 0.2 = 0, that is a = 5 - sqrt(35) = -0.916080 or a = 5 + sqrt(35) = 10.916080."
- H3: "H3 freely sliding spheres, no frequency shows the hand: with the values of H2, on each of the five nets at the same 20 random wave vectors, every squared frequency is the same for K = +0.2 and K = -0.2 within 1e-9."
- H4: "H4 gripping spheres, the turn fades as the square of grain over wavelength, with one sign: with slide stiffness 2/3, twist 0.3, roll 0.3, turning inertia 0.1 and K = 0.2, on each of fcc, bcc, sc and diamond, the push-pull wave's screw number s (turn about the line of travel per diameter of shift along it, cell means) has s(q=0.1)/s(q=0.05) between 3.8 and 4.2 in each of 23 directions, has the same sign in all 23 directions on all four nets, and changes sign with K keeping its size within 1e-6 of itself."
- H5: "H5 gripping spheres, the sideways pair splits in proportion to grain over wavelength: with the values of H4 on fcc, along [100] and along [111], the two slowest waves differ in frequency by a relative amount D with D(q=0.1)/D(q=0.05) between 1.9 and 2.1, and D is below 1e-9 when K = 0."
- R1: "R1 reported, not tests: (a) by dimension counting the level is a pure number N times hbar c / a^2 for a length a, and at the level c^4/(4 pi G) that length is sqrt(4 pi N) Planck lengths; (b) the least quality factor the exchange must have, from the electron's measured lifetime and from the oldest light seen, with figures looked up after this note is fixed; (c) the longest distance over which the inverse-square law of gravity is confirmed, looked up after this note is fixed, and the bound it puts on k0/B at the largest grain allowed; (d) the response at R = 6 d and 12 d for the cavity wave of A2 balanced against the pull, k0/B = 3/(4 sqrt2), relative to the unscreened response; (e) on srs and its mirror with the values of H4, the screw number with K = +0.2, 0 and -0.2 along [100], [110] and [111] at q = 0.1."
- S1: "S1 the headline, by rule. For the level: THE EXCHANGE HOLDS THE LEVEL WITH NO NEW INPUT if some reading passes A1 and is at rest at every size by A2 with its strength fixed by the action, the grain, light's speed, the fine-structure constant and the electron's weight alone; THE EXCHANGE CAN CARRY THE LEVEL BUT ONLY MOVES THE INPUT if a reading passes A1 and A2 only with its own strength put in; THE EXCHANGE CANNOT CARRY THE LEVEL if none passes both. For the hand: A HAND SEATED IN THE VOXEL IS TOTAL AND HIDDEN FROM EVERY FREQUENCY WHILE THE SPHERES SLIDE FREELY if H2 and H3 hold, AND FADES WITH WAVELENGTH ONCE THEY GRIP if H4 holds; a line that fails is named in the headline in place of its clause."

## 5. Worked by head before this note was fixed (declared)

Every item here was reasoned, none was computed.

1. **A1** is the delay law's formula with the impedance kept. I expect it to hold; it
   can hardly fail. Rows for $n = 3$ and $n = -1$ are in that note's table already.
   The rows for $n = 2$ and for a patch of fixed size are new.
2. **A2** is an identity. What I expect from it, and it is the main point of the level
   half: a fixed pull that also leaves the voxel at rest at every size is exactly an
   exchange of energy between boundary and core at a fixed rate per length. The rate is
   the level. So his sentence describes what the level would be, and does not say what
   sets it.
3. **Why rest at every size matters.** The closing near a mass falls as one over
   distance only if an even closing costs nothing (Sources 3). If the core gives the
   voxel a preferred size, with stiffness $k_0$, the closing is screened like a field
   with a rest frequency (*standard*). With $B = 4\sqrt2\,Fd$, which makes the Gauss
   constant equal to $F$, and the cavity wave's stiffness $zFd$ on srs, $k_0/B = 0.53$
   and the screening length is about one grain. So I expect R1 (d) to show the closing
   gone within a few grains. A3 tests the formula where it should be good. I expect A3
   to hold, with errors of a few per cent at $k_0/B = 0.01$; the 10 per cent margin is
   a guess.
4. **A4** is arithmetic on figures from the step before. It can hardly fail.
5. **H1**: known for srs from the spacing step; true for the other four by their
   symmetry.
6. **H2 and H3.** With slide and roll free, the squeeze and the twist are the same
   operator acting on shifts and on turns. Each motion is then a shift pattern with a
   turn proportional to it, and the ratio solves the quadratic in the line, whatever
   the net, the direction or the wavelength. The frequencies depend on $K^2$ only. I
   expect both to hold exactly. What I do not know is whether the numerical check is
   clean where two frequencies happen to coincide.
7. **H4.** With slide resisted, a sphere's turn is held to the net's own local turning,
   which a push-pull wave does not have, and the drive from $K$ starts at the second
   power of the wave number on nets whose spheres sit at centres of symmetry. So I
   expect the square law and the sign opposite to $K$ on fcc, bcc and sc. Diamond's
   spheres are not at centres of symmetry and I do not know what it does.
8. **H5.** I expect a split in proportion to the wave number. I have not worked the
   size, nor whether [100] and [111] differ.
9. **The headline I expect:** the exchange can carry the level but only moves the
   input; the hand is total and hidden while the spheres slide freely and fades once
   they grip, unless diamond fails H4.

Known before fixing, *from memory*, to be looked up afterwards: the electron's lifetime
bound (about $6.6\times10^{28}$ years); bounds on a range for gravity (of order
$10^{16}$ m and more).

## 6. What would have to be true (by head; reported under R1)

- **Lossless to a stated degree.** If a pattern passes its energy through the exchange
  once in each of its own cycles, the exchange's quality factor has to exceed the
  number of cycles the pattern is known to survive.
- **Sealed.** A4.
- **No rest frequency for light.** The core's own number must not be tied to the
  contacts' numbers in the way the sphere's angle was (Sources 4).
- **The size left free.** A2 and A3. This also agrees with the review's finding that
  the full slowing of light needs more and smaller spheres near a mass, or a second
  scale (Sources 7).

## 7. Limits

- The level half is bookkeeping apart from A3, and A3 is a textbook result. It will put
  numbers on an argument. It cannot discover a level.
- The hand's reading in section 3 is mine. If he means something else by a preferred
  curl, H2 to H5 test my reading and not his.
- H2 to H5 are waves of the spheres' centres and turns. The branch has light on a
  different set of numbers. Nothing here says what light feels.
- No measured figure enters a pass rule except in A4, where the figures are carried.

## Sources

Sources 1:

- `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`:76: "| 3 | Wave on each sphere's surface | an action; a speed | -1 | 1 | -1 | 0 | 1 | 0 |"
- same file :80: "| 7 | Fixed pressure, fixed action | an action; a pressure | 3 | -3 | 0.333 | 0 | 1 | 0.667 |"

Sources 2:

- `research/2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md`:48: "link's own. It is an input, a force, and it is the same input as gravity's strength."

Sources 3:

- `research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md`:45: "**One over distance is Gauss's law.** A variable whose energy opposes only differences"
- same file :51: "length of every contact free, so they cannot be what sets the spacing in the first place."

Sources 4:

- `research/2026-12-22_contact-pattern-medium-one-angle-on-each-sphere_result.md`:69: "Frozen (S2): "S2 light with the angles in step: about the state in which every sphere's angle is at rest in step with its neighbours, the two waves of light keep zero rest frequency""

Sources 5:

- `research/2026-12-23_the-push-pull-wave-carries-a-turn-of-one-sense-on-the-loose-net-and-it-fades-once-gripped_result.md`:15: "with no hand show none, and the mirror net shows the opposite."

Sources 6:

- `research/2026-12-23_volume-9-on-transducers-memristors-ports-and-network-equations-a-review_note.md`:43: "1. **The transducer in Volume 9 is a dictionary, and Volume 9 says so.** One constant,"

Sources 7:

- `research/2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md`:219: "to meet. Case A already says something of that kind: a regular net with one scale is"
