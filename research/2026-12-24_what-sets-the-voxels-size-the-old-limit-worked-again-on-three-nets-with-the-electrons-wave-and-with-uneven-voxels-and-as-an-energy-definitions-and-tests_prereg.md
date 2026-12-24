# What sets the voxel's size? The old limit worked again on three nets, with the electron's wave on the same net and with uneven voxels, and the same thing as an energy. Definitions and tests

**Date:** 2026-12-24, 04:36Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Ten lines, V1 to V10. **None is worked at this commit**, and no measured limit has been looked up for it. Paper
only: waves and levels on fixed nets, sums, arithmetic on published limits. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* limits from measurement on one length, and a count of dials against conditions. *Where:* the bulk medium. *How fast:* from long waves to the
top of the band. *How strong:* small signal. *Depends on our net:* asked line by line; the note works three nets so that the answer can be read off.
**Inputs, named as his ruling asks.** Planck's constant (an input by his ruling of 2026-12-23), light's speed, the fine-structure constant, the electron's weight, Newton's
constant (V9 only), and the published limits listed in section 5. **Dials of the medium:** the spacing d, the inertia of a contact, the stiffness of a ring, the charge's hop,
its link, the pull on a contact.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *By head*: worked without paper or script, so it can be wrong.
*Bookkeeping*: could not have failed.

---

## 1. His words

Spoken on 2026-12-24, machine-transcribed, may be misheard; questions, not rulings.

- 04:13Z: "Why is the number huge? What's setting our voxel size, and did we solve for that correctly? We should reevaluate that."
- 04:13Z: "Is size the right way to think about it, or is amount of energy a better way?"

Read (*mine*): the number is the count of voxels across, or inside, one electron. The branch carries "at least $7.7\times10^{14}$", from one limit: d below about $5\times10^{-28}$ m.

## 2. Where the old figure came from (read, not worked)

One measurement, one formula. Light of all energies from one burst arrived in step (GRB 221009A, seen by LHAASO). On our net short waves run slower than long ones, by
an amount that goes as the square of d. So d cannot be large. Three things in it were taken on trust: the convention of the published limit (written there as from memory), our net
alone, and no push between neighboring rings. It is a ceiling. Nothing in it says what d is.

## 3. Definitions

**d.** The distance between the centers of two touching spheres; one voxel's width.
**The medium for light.** One number on every contact. Its rate stores energy with an inertia, alike on every contact; its sum round a smallest ring stores energy with a
stiffness, alike on every ring. **Our net** is srs (three contacts a sphere, rings of ten); **diamond** has four (rings of six), and is our net with the fourth port open;
**simple cubic** has six (squares) and is here as a check that a result does not hang on the net.
**Roll-off** $\beta$. Light's frequency for a long wave is $\omega = ck\,[1 - \beta\,(kd)^2]$. $S = n_x^4+n_y^4+n_z^4$ for the direction $n$: 1 along a cube's edge, 1/3 along its diagonal.
**Ceiling.** The largest d that a measurement allows. **Whichever way the burst lies**: with the smallest $\beta$ of any direction.
**The band's top.** The highest frequency light can have on the net. Nothing above it travels.
**The electron's wave.** As the branch now has it: a charge that hops from sphere to sphere, every smallest ring sending it round reversed. Its sea is half full on simple cubic and a quarter or
three quarters full on diamond. The electron is a unit lifted out of the sea, the positron the place it left. Our own net passes no such wave, so there is nothing to work on it.
**Uneven by** $\sigma$. The inertia of each contact is off by a random share of root-mean-square $\sigma$, one contact independent of the next.

## 4. Known or worked before this note was fixed

- *Carried*: srs's $\beta = 3/16 - S/24$ and the old figure; the speed and the count of waves on diamond and simple cubic; the meeting levels, 0 on simple cubic and $\mp2$ hops on diamond, with
  long-wave speed 2 and $2/\sqrt3$; that a pull $c^4/4\pi G$ and a fixed action pair with about the Planck length, "dimension counting and nothing more".
- *By head, by me, before this note*: **every number in V1, V2, V4 to V8 and V10.** So those lines check pencil work; they are not surprises. In particular: diamond's levels near $-2$ are
  $\mp\sqrt{4\pm V}$ with V going as q, so the electron's wave speeds up and the positron's slows down at first order; the energy at which light parts into a pair; the scattering rate of an uneven medium.
- *From memory, to be looked up and replaced*: the burst's limit ($7.3\times10^{11}$ GeV), light of 2.5 PeV, laboratory limits near $10^{-17}$ on light's direction dependence, the electron's sharpness near
  $10^{-20}$ m, a published limit near $10^{-5}$ on a first-order term for the electron from the Crab nebula.
- **No lean:** which classes of ring-to-ring push part light's two hands on our net (V3). A generic one was seen to do so by the independent audit.

## 5. Rules for the published limits, fixed before any is looked up

1. *Arrival times.* The strongest refereed 95 per cent limit, from arrival times alone, on light slowing as the square of its energy. The convention is read from the paper. Where two analyses of the same burst
   differ, the weaker is used and both are named.
2. *Highest-energy light.* The highest-energy photon in a refereed paper from a named source with a stated error; its central value less one error, and the source's distance.
3. *The electron.* The published limits, if found, on a first-order and a second-order term in its energy; read from the paper or its abstract, and marked which. Its highest known energy: that of the parent of the
   highest-energy light from the Crab nebula, which cannot have less energy than the light.
4. *Direction dependence.* The best published laboratory limit for light, with the frequency it was taken at.
5. *Sharpness.* The published scale from electron-positron scattering.
Each is given with its source. One that cannot be opened is marked as from memory. If rule 1 or 2 moves a ceiling by more than 10 per cent, the new figure replaces the old one and both are shown.

## 6. The lines, fixed before any is worked

- V1: "the old limit: on srs built from its coordinates, with one inertia on every contact and one stiffness on every ten-ring, light's two waves go as omega = c k [1 - beta (k d)^2] with beta = 3/16 - S/24 to 1e-4 in 25 directions; and with the limit the branch used, 7.3e11 GeV, read as speed = c [1 - (3/2)(E/E_2)^2], the largest voxel that passes whichever way the burst lies is 5.0e-28 m to 2 per cent"
- V2: "the other nets: on diamond and on simple cubic there are exactly two waves at each of 25 directions and three sizes of k, alike to 1e-9, with one long-wave speed to 1e-6; beta is (3 - S)/36 on diamond and S/24 on simple cubic to 1e-4; and the largest voxel is 1.62 times that of srs on diamond and 3.24 times on simple cubic, to 1 per cent"
- V3: "what the old limit leaves out: with a push of 0.01 of a ring's stiffness between the rings of one distance class, weighted by the cosine between their axes, light's two waves on srs part in speed as (k d)^p with p between 0.95 and 1.05 for at least one of the five nearest classes; on diamond and on simple cubic none of the five nearest classes parts them with p below 1.9 and at least one parts them with p between 1.95 and 2.05"
- V4: "taking the roll-off away: (a) on simple cubic, a stiffness of 5/3 on each square and -1/12 on each flat pair of squares side by side, with an inertia of 4/3 on each contact and -1/12 on each pair of contacts in line, bring beta below 1e-5 in size in all 25 directions for both waves; (b) on srs and on diamond the one store that lets all rings through a contact push alike moves beta by the same amount in every direction to 1e-4, so that at any setting the spread of beta from least to greatest stays 1/36 and 1/54 to 1 per cent; (c) with (a), the next order and the delay the same burst allows at the highest energy used limit the voxel to between 1e-24 and 1e-22 m"
- V5: "light must get through: the top of light's band is sqrt(3/2), sqrt(3) and 2 sqrt(3) times c/d on srs, diamond and simple cubic to 1e-3, and the highest-energy light seen then limits the voxel to between 1e-23 and 1e-21 m on each of the three with nothing assumed about speeds"
- V6: "the electron's wave on the same net: (a) on simple cubic with half a turn through every square, the energy near the meeting is hbar c q [1 - (S/6)(q d)^2], with no first-order term and alike for electron and positron, to 1 per cent; (b) on diamond with half a turn through every six-ring and the sea a quarter full, the energy is hbar c q (1 + a q d) for the electron and hbar c q (1 - a q d) for the positron, a = 0.2887 to 1 per cent in 25 directions and at every one of the eight meetings; (c) light parts into the pair above k^4 = 64 m^2/(S d^2) on simple cubic along an edge and along a diagonal, and above k^3 = 18 m^2/d on diamond, in units with hbar = c = 1, as found by seeking the least total energy on the exact levels, to 2 per cent; (d) with the highest-energy light seen the voxel is then below a figure between 1e-32 and 1e-30 m on simple cubic and between 1e-42 and 1e-39 m on diamond"
- V7: "uneven voxels: with the inertia of each contact off by a random share sigma, a long wave is scattered out of its line at sigma^2 k^4/(2 pi n) in each unit of length, n being the contacts in a unit of volume, to 3 per cent by a sum over the exact waves at k d = 0.05 on srs and on diamond; with sigma of order one the voxel is then below 1e-34 m by the burst's light and below 1e-35 m by the highest-energy light from our own galaxy, and at 5e-28 m the contacts must be alike to better than 1e-12"
- V8: "the other limits, each alone: direction dependence in laboratory cavities allows a voxel above 1e-16 m; the electron's sharpness allows one above 1e-21 m, and counts only if the charge sits on one voxel; an electron of the highest energy known, if it is a pattern in the medium, shortened by its motion and at least one voxel thick, allows one above 1e-23 m; so each is weaker than light's arrival times by 1e4 or more"
- V9: "what sets it: taken as logarithms, the five measured conditions now in use (light's speed, the electron's limiting speed, the fine-structure constant, the electron's rest energy and, on the fixed-pull reading, the strength of gravity) have rank 5 on the medium's six dials (spacing, inertia, stiffness, hop, link, pull); the one direction left free is d to s d, inertia to s times itself, stiffness and hop to 1/s times themselves, link and pull unchanged; so no condition now on the branch sets d"
- V10: "as an energy: at the old limit hbar c/d is 3.9e11 GeV, 63 J and 7.7e14 electron rest energies, to 2 per cent; the same measurement read as a size differs between the three nets by a factor of 3.24, and read as the energy at the top of light's band it is 0.661, 0.577 and 0.577 of E_2, within 15 per cent of each other"

Reported, not tests:

- R1: "a table of every ceiling with what each one assumes; the electron's length in voxels at each; the limits on the electron's first-order term from fast electrons and from the Crab nebula, and the further hop that would take the term away on diamond; the roll-off of the electron's wave and of light on the face-centred net; the size of a ring-to-ring push that polarized bursts allow; and what could calibrate d, with what each route would need"
- S1: "headline, by clauses. If V1 holds, THE OLD FIGURE IS RIGHT AS A CEILING FOR LIGHT ON OUR NET, else THE OLD FIGURE IS WRONG. If V9 holds, NOTHING IN THE MEDIUM SETS THE SIZE, else THE MEDIUM SETS THE SIZE. If V6 holds, AND WITH THE ELECTRON ON THE SAME NET THE CEILING IS FAR LOWER, ON THE FOUR-PORT NET BELOW THE PLANCK LENGTH UNLESS ONE MORE HOP IS SET BY HAND. A clause whose line fails is written as failed"

**How much of it is a test.** V3's first half is open. V6 and V7 could show my pencil work wrong, and V6 carries most of the weight. V9 is bookkeeping. V1 is a check of an old result by a new script.

**What each outcome would show.** V1 failing: the ceiling the branch has used is wrong. V2: whether the ceiling hangs on the net. V3: how much the ceiling leans on there being no ring-to-ring push. V4: whether
light could be free of the roll-off, and at what price in exact settings. V6 holding: the four-port net treats electron and positron differently, which the search must mend or give up. V7 holding: how alike the voxels must be. V9
holding: the answer to his first question is that nothing sets the size, and it was never solved for.

**What it cannot show.** The size. That a voxel exists. That the electron is a hopping wave: V6 holds only for the branch's present picture of it. That light and the electron share one long-wave speed: that is set by hand here, and a smaller voxel does not mend it
(*standard*, from memory: Collins and others 2004).

## 7. Not done here

A mechanism that would fix the size; none is invented. Loops of the charge acting back on light, but for one standard formula quoted in the result if it is used. A changing d over the age of the universe. No run, no engine.

## 8. Sources

Carried from the branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:222: "below about $5\times10^{-28}$ m if light is on the net"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:224: "| Their ratio | at least $7.7\times10^{14}$ | Not explained by anything on the branch |"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:254: "Planck's constant is an input, and is to be named as one wherever it is used"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:1282: "| diamond | half a turn through every six-ring | a quarter or three quarters | yes |"
- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`:203: "the gamma-ray burst GRB 221009A, seen by LHAASO, show no dependence of speed on energy"
- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`:208: "With the usual convention $E^2 = p^2c^2\,[1 - (E/E_{QG,2})^2]$ (*from memory, not"
- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`:217: "| one number per contact | spread of arrival times | about $5\times10^{-28}$ m |"
- `research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`:108: "| level of the meeting | 0.0000 | $\mp$2.0000 | 0.0000 |"
- `research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`:110: "| speed, least to greatest | 2.0000 to 2.0000 | 1.1544 to 1.1550 | 2.8284 to 2.8284 |"
- `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`:124: "That the Planck length pairs with a force near $c^4/G$ is dimension counting and"
- `research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md`:180: "the grain is $2.07\sqrt{b/n_5}$ Planck lengths. Neither pure"
