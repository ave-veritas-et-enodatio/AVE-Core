# The three extra waves of the twisted background: can a charge feel them, do measurements rule them out, and do four fixed ports on a voxel take them away? Definitions and tests

**Date:** 2026-12-24, 03:56Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Seven lines, numbered on from Q20. **None is worked at this commit**, and no published figure
has been looked up for it yet. Paper only: levels and stiffnesses of fixed matrices, sums over them, one decay rate, arithmetic on published
figures. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* small-signal waves of the spheres' own turning on a full-scale background. *Where:* the bulk medium. *How fast:* from
still up to the electron's rate; the fastest electrons seen. *How strong:* small signal, and full scale for Q21. *Depends on our net:* it is
about diamond, the four-port net, where the background was found.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the electron's weight, and the grain bound $d<5\times10^{-28}$ m. **Dials
of the medium:** the contact's grip on twist $K$, the sphere's moment of inertia $I$, and in Q27 the ports' hold $P$.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. His choice

By a tap on a card at 03:42Z on 2026-12-24: "Test the three extra waves", offered as the quickest way to find out if the twist idea is wrong.
Paper only. It is not a ruling.

## 2. What the waves are

*Carried*: on diamond the background is every voxel turned by 120 degrees about the line to the next. The energy of a contact depends only on how far
the turn between its two voxels is from that. So if every voxel's own frame is turned by one and the same amount, nothing changes and nothing is paid.
A slow, long wave of that turning costs little: three waves, one for each axis, with a rate of $0.816\,k\,d\sqrt{K/I}$. Light has two
waves and neither is these. **In motor terms** (*mine*): the rotors are all locked to one another through the
contacts, but nothing locks them to the stator.

## 3. Definitions

**Carried by the hop.** *Put in, as in lines Q8 and Q9:* when the charge's unit passes from one voxel to the next it is turned by the turn between
the two voxels, the short way round.
**Carried in time.** The same rule for a voxel that turns where it is: the unit on it turns along. If not, the unit is **left behind** in time.
**Copy label.** The unit's two parts double every level of the plain hop with half-turn rings. That doubling is not the electron's spin, which
comes from how the levels meet. Call it the copy label, and its three turning matrices $\tau$.
**The wobble.** The spread of a contact's turn about 120 degrees, at rest, from Planck's constant alone. A contact changes which way is the short way
round 60 degrees off, and a ring sign flips.
**The scale $f$.** A slow wave turns voxels by $w$; its energy of motion per volume is $\tfrac12(I/v)\dot w^2$, with $v=8d^3/3\sqrt3$ for one
sphere's share. $f=\sqrt{(I/v)\,\hbar c^3}$, an energy, stands in the denominator of any coupling to it: large is weak.
**Extra heat.** The usual count of light things in the early universe, in units of one neutrino. Used as a measured limit only; how the background
formed stays parked.
**Four fixed ports.** A voxel touches only at four places fixed on it, in the four directions of its contacts; on alternate voxels of diamond
these point the opposite way, as the net has them. A turn that takes the ports off the contacts costs $\tfrac12Pw^2$ for a small turn $w$.

## 4. Known or worked before this note was fixed

- By head: Q21, since turning the unit along with the voxels undoes it. Q22, for the same reason. Q27, since turns of 120 degrees about the four
  contact lines carry the four lines into themselves; and a hold that is alike in every direction adds $P$ to every stiffness.
- By head, for Q23: the energy of the wobble is half the energy at rest, there are two contacts and three ways to turn for each sphere, and the mean
  square rate is $4K/I$; so the constant is at most 1.5 and probably near 1.4.
- By head, for Q24: with the smallest inertia of Q23 and light's speed, $f$ is about $10^{12}$ GeV at the coarsest grain. From memory the
  star limit on a light field coupled to the electron is about $4\times10^{9}$ GeV.
- By head, for Q25: a charge that feels $\tfrac12\hbar\dot w\cdot\tau$ and outruns the wave loses energy at $3p^4/320\pi f^2$ in natural units.
- By head, for Q26: from memory each such wave adds 0.027 if it shared its heat only when all known particles were hot, so three add 0.08; and 1.7 if
  they still shared it when the neutrinos let go. From memory recent totals are 2.8 to 3.0 with an error of 0.12 to 0.17, against 3.044 expected.

## 5. The lines, fixed before any is worked

- Q21: "still waves are not felt: on diamond, with every voxel of a block of 16 turned away from the background by its own random amount, so that no contact is more than 60 degrees off, the levels of a unit carried by the hop are those of the undisturbed background to 1e-10 hops, in 100 draws at 5 wave vectors each"
- Q22: "moving waves: seen from the voxels' own frames, all that is left of any turning of the voxels, even or uneven, is for a unit left behind in time half of hbar times each voxel's rate of turning on the copy label, and for a unit carried in time nothing; so the waves act on the copy label only, and never on the electron's spin or on how the levels meet"
- Q23: "the wobble: at rest the mean square of the whole turn of a contact away from 120 degrees is C hbar / sqrt(K I) with C between 1.2 and 1.5 for a contact whose own twist is 120 degrees; so a root mean square wobble of at most 20 degrees, a third of the way to a flipped sign, needs sqrt(K I) of at least 9 to 13 hbar"
- Q24: "stars: with the waves at light's speed, the least inertia allowed by Q23 and the coarsest grain light allows, the scale f is at least ten times the published lower limit for a light field coupled to the electron from the cooling of stars"
- Q25: "speed: if the unit is left behind in time, the most energetic electrons seen to arrive would lose their energy in less than a second to waves slower than light by more than 1 part in 10^15; so the waves must be as fast as light to that accuracy or faster, which fixes K d^2 / I by hand"
- Q26: "heat: three waves that shared their heat only when all known particles were hot add 0.08 to the count of light things, to two figures, and 3.044 plus this lies inside the 95 per cent range of every one of the latest published totals from the oldest light that are looked up"
- Q27: "ports: in the background every voxel is turned, from its neighbour on the net and from the first voxel, by one of the twelve turns that carry the four contact lines of diamond into themselves, so four fixed ports stay on the contacts; and with a ports' hold P the background stays exactly at 120 degrees and the least rate of any wave of turning is sqrt(P/I), so no soft wave is left"

**How much of it is a test.** Q21, Q22 and Q27 can hardly fail; they are what the finding would rest on. Q23 fixes a number. Q24, Q25 and Q26 set the
waves against measurement. I lean to: Q24 holds, Q25 holds, Q26 fails for the lowest of the totals.

**What each outcome would show.** Q24 failing kills the free waves unless the charge is carried in time. Q25 holding means that free waves which the
charge can feel need a finely set speed or one above light's. Q26 failing means that the free waves are in tension with the oldest light even if no
charge feels them, unless the early universe was never hot enough to share heat with them. Q27 holding means that a voxel with real ports has no such
waves, and the test does not bear on the twist idea.

**What it cannot show.** That voxels have ports, or a moment of inertia, or that a charge is carried. Anything on how the background formed.

## 6. Not done here

What light's own pattern feels of the waves (by head very little: the lowest join allowed has two powers of the grain). Knots and lines in the
turning. His question on neighbors lining up and the (2,3), which is next. No run, no engine.

## 7. Sources

Carried from the branch:

- `research/2026-12-24_a-twist-at-every-contact-makes-the-background-on-diamond-and-the-closing-of-the-rings-holds-it-with-no-feed-a-one-way-turning-cannot-be-paid-for-by-the-expansion-not-on-our-net_result.md`:122: "- Three soft waves. Turning every sphere by one and the same amount costs nothing, so slow waves of turning cost little. There"
- `research/2026-12-24_a-twist-at-every-contact-makes-the-background-on-diamond-and-the-closing-of-the-rings-holds-it-with-no-feed-a-one-way-turning-cannot-be-paid-for-by-the-expansion-not-on-our-net_result.md`:125: "- Four copies, not two (*mine*, by count): the two-part unit has each level of the one-part hop twice."
- `research/2026-12-24_a-twist-at-every-contact-makes-the-background-on-diamond-and-the-closing-of-the-rings-holds-it-with-no-feed-a-one-way-turning-cannot-be-paid-for-by-the-expansion-not-on-our-net_result.md`:68: "decides which way a contact counts as turned, and the signs are not settled. On diamond the wobble has to reach 60 degrees."
- `research/2026-12-24_our-net-is-the-four-port-net-with-one-port-shut-on-every-voxel-an-inside-alone-or-twisted-material-does-not-give-the-background-and-a-half-shut-port-sets-the-two-hands-apart_result.md`:152: "They come from the voxels' own turning on diamond"

