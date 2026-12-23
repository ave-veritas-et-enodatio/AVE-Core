# What sets the level: a net that takes in spheres as it stretches. The pull, who sets it, and what stays steady as the net grows

Date: 2026-12-23. Branch `analysis/voxel-pitch-kill-tests`. Test note: the setting, the
tests and the rule for the headline are fixed here before any of them is worked and
before any measured figure is looked up. The result goes in a later commit. Hypothesis
level. Nothing here is a ruling. Paper only: energy accounting for a net at rest,
eigenvalues of fixed matrices, and arithmetic against published rates. No stepping in
time and no relaxation.

**Tags.** Kind: energy accounting at rest, static stability, and rates held against
measurement. Where: bulk, the whole net and its long waves; nothing here is local to a
pattern. How fast: from rest up to the long waves; the taking in of spheres is taken to
be slow against a wave crossing one grain. How strong: large signal for the level
itself (the operating point), small signal for the waves about it. Depends on our net:
A1, A4, B1 to B5 and C1 no; A2 is worked on two nets to show it does not; A3 yes, and
is worked on two nets to show how.

**Labels.** *Grant*: his words. *Standard*: textbook, from memory, not retrieved today.
*Exact*: a count or an identity. *Put in*: an assumption carried from an earlier note.
*Mine*: my argument, unaudited.

## 0. In plain words

Every step so far fixes rates and shapes and leaves one thing free: a level. The last
two results put that level at the far boundary. Grant asked whether the level could
belong to the whole net, with the background radiation and the growth of the universe
taken in, and offered that new voxels appearing between the others could be what keeps
the system going. He then said yes to working one step on it.

The step asks three things of a net that may take in spheres as it stretches. Does that
give a pull on each contact that ignores the spacing, which the delay result needs? Is
the level then set by the whole net? Do gravity's strength and the fine-structure
constant stay steady while the net grows? Each is turned into tests below. Most of the
algebra was worked by head beforehand, and section 5 says so line by line, so that only
the retrieved figures and the matrices can still surprise.

## 1. His words

*Grant*, spoken 2026-12-23 after the fixed-pull result (machine-transcribed; may be
misheard), and one typed line:

- 17:27Z: "Feels like we're not physically thinking through the full picture enough.
  Could we be describing an eigenmode between the amount of energy that needs to be
  distributed throughout the total number of voxels? So somewhat of a Machian boundary,
  but also taking into account CMB. And or the expansion of the universe."
- 17:27Z: "Yeah, the expansion of the universe, especially if new nodes or voxels are
  being created in between all the others voxels, that would mean that a consistent,
  constant expansion is always present, which could be the driving, sustaining force for
  a dynamic system that is stable."
- 17:29Z, typed, to the step as proposed to him: "Yes start it in parallel".

He set the cosmology side aside on 2026-12-21. His yes reopens it for this step only.
What he was answered in the meantime is recorded, as not yet checked, in section 9A of
`research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`. Section 5 below says by
head where that answer looks right and where it does not.

## 2. The corpus already holds a form of this

His second remark is the corpus's own account of the growth (Sources 1 to 9), which
this branch has not used so far:

- growth is new lattice being made, not old lattice stretched, so that the density of
  nodes stays fixed (Sources 1);
- the rate of growth is the rate at which new lattice is made (Sources 2), tending to a
  fixed value of 69.32 km/s/Mpc (Sources 3, 6);
- the making gives off heat to the background radiation (Sources 4) and makes dark
  energy slightly stronger than a constant (Sources 5);
- gravity's strength and that fixed rate are one relation, not two results (Sources 8),
  and gravity's strength is entered as the third input, named for the far boundary
  (Sources 9).

Two things are checked against measurement here because the tests need them anyway: the
69.32 against the steady part of the measured growth (the corpus compares it with
today's rate, Sources 7), and whether dark energy is measured to be constant. Nothing
else in those leaves is examined, and none is edited.

## 3. Problem space and solution space

**Asked.** For a net of equal spheres joined by links that pull, held in one of three
ways, what fixes the spacing, what fixes the pull on a link, whether the net can rest,
and what an observer made of the net's own patterns could see change as it grows.

**Three ways to hold a net.** (W) *Walls*: the count of spheres and the volume are both
fixed. (P) *Outside pull*: the count is fixed and the far boundary pulls with a fixed
force per area. (O) *Open*: spheres may enter or leave at a fixed price each, which may
be nothing. His second remark is (O) with the taking in spread through the net.

**Not asked.** How a pattern makes the spacing close near it; how a sphere is made; how
the material first formed. No model of the making is put in beyond "slow".

## 4. Setting and symbols

Spheres are points, as in the last step. Each has $z$ links of length $d$. A link's
energy is $w(d)$ and its pull is $F(d) = w'(d)$, positive when it pulls. The energy of a
sphere is $e = (z/2)\,w$ and its volume is $v = c\,d^3$, with $z = 3$, $c = 2\sqrt2$ on
srs and $z = 12$, $c = 1/\sqrt2$ on the face-centred cubic net. The slope of the pull is
$x = d\,F'/F$ at the operating point. A pull that ignores the spacing is $x = 0$; a
fixed pull per area is $x = 2$.

*Put in*, carried from the delay-law result (Sources 10 to 12): the stiffness on a ring
of light's medium is a fixed number times $F d$; the action is fixed; a pattern's rest
energy goes as that stiffness; lab lengths follow the count of spheres (the crowded net
of Sources 15). With these, that note's exponents are $1 + x$ and $-(1 + x)$, the
fine-structure constant does not shift, clocks slow by the full amount, and the figure
for the bending of light is

$$\gamma = \frac{1}{1 + x} .$$

Its rows 5 and 7 are $x = 0$ and $x = 2$. These four assumptions are the weakest part of
the step. If one is wrong, A4 and the headline go with it, and the result note is to say
so.

## 5. Worked by head before this note (declared; *mine* unless marked)

1. *Exact.* Open balance. Least energy over the count at a fixed volume gives
   $e - v\,e'(v) = \mu$ for a price $\mu$, that is $w - d\,F/3 = 2\mu/z$. The spacing is
   then fixed by the link law and the price, and not by the size of the net. At no price
   the pull per area equals the energy per volume.
2. *Exact.* Bulk modulus from the energy: $K = v\,e''(v) = (zFd/18v)\,(x - 2)$. Rest
   under (P) or (O) needs $K > 0$, so $x > 2$. A pull that ignores the spacing has
   $K < 0$.
3. On the face-centred net, by hand: $B_{11} = (1 + x)$, $B_{44} = (3 + x)/2$,
   $B_{12} = (x - 5)/2$ in units of $Fd/v$, so $(B_{11} + 2B_{12})/3 = (2/3)(x - 2)$,
   which is item 2. On srs at $x = 0$ the last step's figures (Sources 13) give
   $B_{11} = 0$, $B_{44} = 0.25$, hence $K = -1/3$ in the same units, which is item 2
   again. So A2 is known to hold at five of its eight points.
4. With section 4, $x > 2$ gives $\gamma < 1/3$. Cassini's figure (Sources 12) needs
   $|x|$ below about 5 parts in 100,000.
5. Hence the expected answer to his first question: an open net, or one held by an
   outside pull, cannot rest at the law the bending needs. Only walls can hold such a
   net, and then only if its waves are stable, which depends on the net (A3).
6. Hence the expected answer to his second: the whole net can act on a link only
   through the spacing, and the bending says the pull does not depend on the spacing. So
   the level of the pull would be the link's own, an input, and the whole net could set
   only the spacing.
7. *Exact*, dimension counting: an action, a force and a length make no pure number. So
   with only an action and a force as hardware, nothing measurable depends on the
   spacing (C1).
8. *Standard.* Three known ways to a pull that ignores stretch. A soap film: material
   enters at a fixed price, which is (O) and gives a fixed pull per area, $x = 2$ at
   best. A material flowing at its limit: fixed only while it is stretched further, and
   stiff the moment it closes, as it must near a mass. A line whose energy is in
   proportion to its length: fixed at every length and both ways, which is the fixed
   pull itself by another name. The answer he was given names only the first.
9. *Standard.* A lossless pattern needs no drive to last. A drive with a matching loss
   can fix a size, but only in a time of about one over its rate (B4). Steady growth
   stretches waves and takes energy from them; it does not feed them.
10. *Standard.* Gauss's law on the net (Sources 14) has no answer at rest when matter is
    spread evenly through all of space: the closing would grow as distance squared. So
    the net as a whole cannot be at rest. Milne and McCrea showed in 1934 that Newton's
    law gives the standard equation of the growth this way. This is the sense in which
    the growth is the whole net's own uniform motion.

## 6. The tests

- A1: "Open balance (an identity; it can hardly fail). Three link laws, each with a fixed energy per link: a spring, w = 0.1 + (d - 1)^2/2; a 12-6 law, w = 1.4 + 4(d^-12 - d^-6); and a pull rising as the cube of the length, w = 1/12 + d^4/4. Spheres enter at no price. On srs the count that makes the energy in a box least is found for boxes of volume V, 2V and 10V, among taut states with a positive bulk modulus. Holds if the three spacings agree to 1 part in 1e8 for each law and if, at that spacing, the pull per area z F/(6 c d^2) equals the energy per volume z w/(2 c d^3) to 1 part in 1e8."
- A2: "Bulk modulus two ways (a check of the bookkeeping; by algebra it should hold on any net). On srs and on the face-centred cubic net each link is given a lengthwise stiffness x F/d and a pull F. From the long waves, B11 is the mass per volume times the squared speed of the push-pull wave along a cube edge, B44 that of the sideways waves along a cube edge, and B12 follows from the push-pull wave along a face diagonal, whose value is (B11 + B12 + 2 B44)/2. Holds if (B11 + 2 B12)/3 equals (z F d/(18 v))(x - 2) to within 1e-5 F/d^2 on both nets at x = 0, 1, 3 and 6."
- A3: "Holding its shape between walls. On a 12 by 12 by 12 grid of wave-vectors of each net's repeating cell, the smallest restoring force is found at every wave-vector, leaving out the three motions of the whole net at zero wave-vector. A wave-vector fails if its smallest value is below 1e-9 F/d. Reported for srs and for the face-centred net at x = -0.05, 0 and +0.05. Written beforehand: srs has none failing at +0.05, 506 at 0 (the last step's count) and some at -0.05; the face-centred net has none at any of the three."
- A4: "Rest under an outside pull per area, or open to spheres at a price. Rest needs a positive bulk modulus, which by A2's formula needs x > 2. With section 4, gamma = 1/(1 + x). Holds (such a net can match the measurement) if some x > 2 gives gamma - 1 within (2.1 +/- 4.6)e-5, Cassini's figure at two standard deviations. As a numerical check of the algebra, the energy per volume of the fixed-pull law, w = w0 + d on srs with w0 = -0.5 and with w0 = +0.5, is scanned over spacings from 0.01 to 100: reported is whether it has a least value inside that range. Written beforehand: no x > 2 passes, since gamma is below 1/3; and the fixed-pull law has no least value inside the range, its one turning point (at d = 0.75 for w0 = -0.5) being a greatest value."
- B1: "Gravity's strength following the growth. If the level of the pull followed the present rate of growth, so that G went in proportion to H at each epoch, G would change by -(1 + q) H a year, with 1 + q = 1 + Om/2 - OL for a flat universe with matter share Om and dark-energy share OL. Passes if (1 + q) H is no larger than the tightest published bound on the yearly change of G that is retrieved, taken at two standard deviations. Written beforehand from memory: H about 7e-11 a year, 1 + q about 0.45, bound about 1e-13 a year, so it fails by a few hundred."
- B2: "Bound bodies carried apart. If new spheres carried bound bodies apart at the full rate, every orbit would grow by H a year. Ranging to the Moon and the planets bounds a steady growth of an orbit about as tightly as it bounds a changing G, since an orbit grows by -(dG/dt)/G a year when G changes. Passes if H is no larger than the bound used in B1. Written beforehand: fails by several hundred."
- B3: "Crowding round a moving mass made of new spheres. Needed: the crowding at the Earth's surface, U = G M/(R c^2), made again in the time the Earth moves its own diameter along its orbit, a rate U v/(2R) a second with v the orbital speed. Available: 3H a second. Passes if needed is no larger than available. Written beforehand: needed about 1.6e-12 a second, available about 7e-18, so it fails by about 2e5."
- B4: "A drive at the rate of the growth setting a pattern's own level. A drive that sets a level acts in a time of about one over its rate, here 1/H. A newly made muon has its rest energy within its own lifetime of 2.197e-6 s. Passes if 1/H is no longer than that lifetime. Written beforehand: fails by about 2e23."
- B5: "A fixed rate of taking in spheres as the whole growth. From the retrieved fit of the standard model of the growth, H at the release of the background radiation (redshift 1090) over H today is sqrt(Om (1+z)^3 + Or (1+z)^4 + OL), with the radiation share Or = Om/3401. Passes if the ratio is 1 within 10 per cent. Written beforehand: about 2e4, so it fails; a fixed rate can be at most the steady part, H0 sqrt(OL)."
- C1: "Stretching or new spheres (dimension counting; no number; it can hardly fail). With an action and a force as the only hardware that carries units, and every pure number fixed, no measurable ratio depends on the spacing. So a uniform stretch of the spacing cannot be seen, the measured redshift can only be a growing count of spheres between far bodies against the count across an atom, and constants in atomic units are steady by construction. What the measured steadiness of G and of the fine-structure constant then bounds is the drift of the model's pure numbers: reported as the retrieved bounds divided by H."
- R1: "Reported, not tests. (a) The slope Cassini allows, x = 1/gamma - 1. (b) The pull as a stress, c^4/(4 pi G d^2), at the largest grain allowed (5e-28 m) and at the Planck length, against the retrieved energy per volume of dark energy, 3 OL H0^2 c^2/(8 pi G), and of the background radiation, 4 sigma T^4/c at 2.7255 K. (c) The corpus's 69.32 km/s/Mpc against H0 sqrt(OL), for the fit's own H0 and for the retrieved distance-ladder H0. (d) The retrieved limits on whether dark energy is constant."
- S1: "Headline rule. If A4 and B1 both come out as written beforehand, the headline says that the level of the pull cannot be set by anything that changes as the net grows, and that a net open to spheres at a price, or held by an outside pull per area, cannot rest at the law the bending of light needs. If either comes out otherwise, the headline says which, and the expectation written here is reported as wrong."

## 7. Figures known beforehand (from memory, not retrieved today)

Present rate of growth 67 to 73 km/s/Mpc, about 7 parts in $10^{11}$ a year. Matter
share about 0.315, dark-energy share about 0.685. Bounds on the yearly change of
gravity's strength about 1 part in $10^{13}$, from laser ranging to the Moon and from
ranging to the planets. Bounds on the yearly change of the fine-structure constant
about 1 part in $10^{18}$ or tighter, from optical clocks. Background radiation at
2.7255 K. Muon lifetime 2.197e-6 s. Earth: $GM = 3.986\times10^{14}$ m$^3$/s$^2$, radius
6,371 km, orbital speed 29.78 km/s. Cassini's figure was read through a tool this
morning for the delay-law note. A measurement published in 2025 reported hints that dark
energy is not constant; its figures are not remembered and are to be retrieved.

The figures in B1 to B5 and R1 are retrieved only after this note is committed. Those
read through a tool are labelled as read through a tool and not checked by eye.

## 8. What this step does not do

It does not derive why the spacing closes near a mass. It does not say how a sphere is
made, or what the store is. It does not open formation, the dark sector or the far
boundary beyond the tests above. It makes no run: every number is the eigenvalue of a
fixed matrix, the least value of a written function, or arithmetic on published figures.
A net that is not regular is not built. If the result needs one, that is a run and
needs his word.

## Sources

- `manuscript/ave-kb/vol3/cosmology/ch04-generative-cosmology/lattice-genesis-hubble-tension.md`:10: "metric expansion is modelled as the discrete, real-time **crystallisation** of new"
- same file :12: "the Hubble Constant ($H_0$) is not a velocity, but the **LC Crystallisation Rate**"
- same file :25: "the underlying hardware generation rate asymptotes to this geometric bound"
- `manuscript/ave-kb/vol3/cosmology/ch04-generative-cosmology/cmb-thermal-attractor.md`:10: "The continuous injection of latent heat into the photon gas (Cosmic Microwave Background) forms a permanent asymptotic thermal floor."
- `manuscript/ave-kb/vol3/cosmology/ch04-generative-cosmology/phantom-energy-equation-of-state.md`:20: "guarantees a stable **Phantom Energy** state ($w < -1$)"
- `manuscript/ave-kb/common/full-derivation-chain.md`:584: "**Step 1: Asymptotic Hubble Constant.**"
- same file :594: "(Planck 2018: $67.4 \pm 0.5$, SH0ES: $73.0 \pm 1.0$---the AVE"
- `manuscript/ave-kb/common/mathematical-closure.md`:168: "one identity in (G, H_∞), not two independent predictions"
- `src/ave/core/constants.py`:187: "# Input 3: The Machian boundary"
- `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`:78: "| 5 | Link carrying a fixed force, fixed action | an action; a force | 1 | -1 | 1 | 0 | 1 | 1 | **Passes** (by construction) |"
- same file :80: "| 7 | Fixed pressure, fixed action | an action; a pressure | 3 | -3 | 0.333 | 0 | 1 | 0.667 | Impedance and clocks right; light two thirds |"
- same file :99: "| Light slowed near the Sun (Bertotti, Iess and Tortora 2003, Cassini) | $\gamma = 1 + (2.1 \pm 2.3)\times10^{-5}$, so the slowing per 2U is 1 within about 1 part in 100,000 | 1 |"
- `research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md`:37: "**What the net does resist is turning, and only turning** (added after). With the sphere"
- same file :178: "$F = c^4/(4\pi G) = 9.63e42$ newtons. If the variable's stiffness is $B = b\,F_0 d$,"
- `research/2026-12-23_settling-the-far-boundary-and-four-circuit-basics-a-review-of-todays-steps-what-stands-and-what-is-redone_note.md`:149: "**B. A crowded net.** $g$ is up by $U$ and $\tau$ is up by $U$, with $N$ fixed. This"
