# Does an electron run clear while the voxels move? Voxels handed along with a mass, voxels that swap neighbors, and one slow-down for the electron and light near a mass. Definitions and tests

**Date:** 2026-12-25, 18:52Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Fifteen lines, Q1717 to Q1731. **None is worked by a script at this commit;** section 8 says what is known by head or from print. Paper only: rows of nets that stand still, their levels by linear algebra, one exactly solved ring, closed formulas. No engine, nothing stepped in time, no file on `main` edited, no claim minted. No black holes.

**Tags.** *Kind:* the electron's wave and light's, on a net of voxels that move. *Where:* bulk, far from other particles; near a mass where said. *How fast:* waves long against a voxel. The voxels move far slower than their own beat, except in Q1728 to Q1730. *How strong:* small signal. A swap of neighbors is a large change of a few voxels. *Depends on our net:* Q1721 to Q1724 are for nets with no order, as foams and as four-port voxels. The rest does not, but for the spacing.
**Inputs, named as Grant's ruling asks.** **Planck's constant** (Q1722 to Q1724, Q1728 to Q1730, and every sum over a noise or a filled sea). Light's speed, the strength of gravity, 1/137, the electron's weight. The spacing: $3.5\times10^{-29}$ m, the most that four ports allow, with the Planck length beside it. A foam's own ceiling is not worked here.
**Working assumptions.** (1) *Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one. Q1729 and Q1730 rest on it. (2) **A contact stores by its area over its gap (question 210), and voxels may flow (question 220). Both are the coordinator's picks. Grant has not answered them and can change them.** Marked [A/g] and [flow] wherever used.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Identity*: could hardly have failed.

---

## 1. What is asked, and by whom

**Not chosen by Grant.** The coordinator picked it at 18:29Z, and *Grant* can redirect it. It is shared with the lane on voxels that form under tension. That lane takes the net frozen as it fell, and one new voxel (section 9UB, Q1415 to Q1429). This one takes the net in motion. It is what section 9WA left open: a mass that moves has to hand voxels along, and nobody had asked what that does to an electron.

*Grant,* typed in the project chat at 18:34Z, on what a voxel is like: "I'd say foam, but the spherical might be the perspective if you were inside a voxel looking out." It is a lean and not a ruling. So the voxel here is a **bubble** first, and the four-port voxel stands beside it.

## 2. Words, defined

- **Foam with no order:** middles thrown at random, no two nearer than 0.8 of the mean spacing $s$. A **bubble** is all that lies nearer to its middle than to any other. A **contact** is the wall between two bubbles, with area $A$, cut midway across the **gap** $g$ between the two middles. A bubble has some 14 contacts. Four bubbles meet at a **corner.**
- **Four-port voxel:** a corner of the foam taken as the voxel, as in section 9EE. Its contacts are the lines of the foam, where three bubbles meet.
- **Swap:** two bubbles lose their contact and three others gain a line, or the other way round. In a foam the wall that goes has three sides. The bubbles keep their number. The corners go from two to three, or from three to two.
- **The electron:** two halves of opposite hand, each with a two-part amplitude at each voxel. *The bare hop:* half the area times the spin matrix along the contact. *The second tie* (from the other lane, strength 1): between the halves, area over gap times (here less there). It clears the net's own slow states. *The weight:* a tie between the halves at each voxel, so much per room. All put in by hand.
- **Drift:** the mean motion of the voxels round a place. **Jiggle:** what a voxel does beyond the drift.
- **Carried along:** the rule I put in for a wave on moving voxels. The wave goes with the drift. If a wall moves beyond the drift, the room it sweeps passes to the other side with its share of the wave, the mean of the two sides. The spin's axes turn with the drift.
- **Noise:** half a quantum for each of light's levels. **Filled sea:** the electron's levels below nought, all filled.
- **Real and unreal swaps.** A *real* swap happens at a time and could leave energy behind. If the whole vacuum is in its lowest state nothing happens at any time, and yet the arrangement is not settled. That is what I call **trembling.** Its rate is $J/\hbar$, with $2J$ the energy between the two ways one swap can sit evenly.
- **Beat:** $\hbar c/s$, $5.6\times10^{21}$ eV at $3.5\times10^{-29}$ m.

## 3. By head: why these questions

1. **Every wall of a bubble adds up.** The areas with their directions close to nought on any closed surface. So a wave that is the same everywhere is an exact level on every foam, at every moment of any motion. An electron at rest should feel nothing at all of what the voxels do.
2. **Its spin is another matter.** Light's directions sit on the walls and turn with them. The spin's axes are an extra, and nothing in the hop says that they turn. The standard theory asks for half the curl of the drift.
3. **A pattern that lasts makes fog.** One that does not last can not. In liquid helium at low temperature there is no pattern at all, and an electron put into it flies without drag, up to 46 m/s ([measured](https://eprints.lancs.ac.uk/32514/), Allum and others, 1977). Above that it makes ripples. So the question is less whether there is a pattern than whether it stands still.
4. **Somebody has to pay for a swap.** That is *Grant*'s ledger, and it may decide more than the scattering does.

## 4. The measured limits, looked up today except as marked

| | what | value |
|---|---|---|
| L1 | a neutron's spin that knows a direction among the stars | under $6.7\times10^{-34}$ GeV (Allmendinger and others, 2014) |
| L2 | the same for an electron | under $1.5\times10^{-22}$ eV (Heckel and others, 2008) |
| L3 | an electron's top speed that differs with direction, against light's | the numbers $c_{TJ}$ under $6\times10^{-15}$ to $3\times10^{-13}$ (Altschul, 2010) |
| L4 | gravity's waves lost on the way | under $6.75\times10^{-4}$ a megaparsec, 95 in 100 (Lu and others, 2018) |
| L5 | a fast pulsar that hardly slows, 3.46 ms | loses $4.2\times10^{25}$ W (PSR J2322-2650) |
| L6 | a rest rate of gravity's waves | under $1.92\times10^{-23}$ eV, so a stiffness under $2\times10^{10}$ Pa (section 9EE) |
| L7 | gamma rays from everywhere | $7.3\times10^{-6}$ a square centimeter, second, steradian and GeV at 0.45 GeV, index $-2.10$ (EGRET); below 30 MeV I take twenty times the same trend |
| L8 | highest light seen | 3.7 PeV (section 9EE); electrons of 2.3 PeV in the Crab nebula |
| L9 | the Earth's turning that nothing explains | under $10^{12}$ W (*from memory*, a generous figure) |

## 5. What would count as what

Fixed beforehand.

- **An electron runs clear while the voxels move,** if an electron at rest feels nothing (Q1717), a swap hands it on without a jump for at least one way of sitting on the net (Q1721 or Q1722), it is slowed near a mass by the same share as light (Q1731), and the motion that gravity asks for (Q1725) lies inside what Q1726 to Q1728 allow.
- **Only if the vacuum is a quiet liquid,** if in addition the noise ties the voxels down where they lie (Q1724) and nothing may be lost in a swap (Q1726).
- **It does not,** if every way of sitting jolts it, or if what gravity asks for is more than what is allowed.

## 6. The lines, fixed before any is worked

**At rest, and carried along**

- Q1717: "an electron at rest feels nothing of how the voxels move: an even wave is an exact level, at plus and minus the weight, on every one of a row of foams that leads through at least 100 swaps, and on the four-port nets of the same corners, to 1e-12 of a beat, with the second tie and without; and handing on the wave with the room that passes through a wall keeps the electron whole to rounding"
- Q1718: "in a slow shear a bubble's walls turn on the average at half the curl of the drift, within 5 per cent on foams of 1,000 bubbles, and in a pure stretch at less than 0.05 of its rate; and a long wave that is carried along moves at 1.00 of the drift, within 5 per cent"
- Q1719: "if the spin's axes stayed put while the voxels turn, a spin at rest on the ground would turn against it by up to 8e-11 radians a second, once round in some 2,500 years, in step with the stars: 3e3 to 1e4 times under the best limit for electrons and 10 to 100 times under the best for neutrons"
- Q1720: "if the drift carried the electron by another share than light, the electron's top speed would hang on direction; the Sun's drift at the Earth is 4.9e-11 of c, so the two shares agree to 2 parts in 100 or better"

**Swaps, one at a time**

- Q1721: "for an electron on the bubbles a swap is seamless: the contact closes as the square of the way that is left (power 2.00 within 0.05), no bubble is made or lost, and no level jumps by more than 1e-6 of a beat, with the second tie or without"
- Q1722: "for an electron on the corners a swap makes or ends a voxel: with the bare hop the best fixed rule misplaces 0.01 to 0.1 of (ks)^2 of what was there, three into two has no rule without loss, and the filled sea jumps by 0.3 to 5 beats"
- Q1723: "light's noise holds a closing wall open [A/g]: the level that sits on it rises as one over the root of the wall's width; because lines come whole the push ends in a hump, 1 to 10 beats high at a width of 0.05 to 0.3 of the spacing, and goes to nought with the wall; so a wall can close and leave nothing behind"
- Q1724: "so a foam that lies still is not free to flow: one bubble moved by a tenth of the spacing changes light's noise by 0.05 to 2 beats and the electron's filled sea by 0.05 to 5 (medians), where gravity's waves allow a stiffness of 1e-78 of that measure; only a foam whose arrangement is not settled can flow, as liquid helium does"

**How often, and who pays**

- Q1725: "what moving masses ask for [flow]: the Earth's turning has sheared the foam at the ground by 1e4, to a factor of 2, since the Earth formed, and the fastest pulsars shear theirs by 1e3 a second, to a factor of 2; neighbors then pass each other at under 1e-25 m/s"
- Q1726: "what may be lost: a swap leaves behind less than 1e-82 of a beat, by the Earth's turning; and a flow may rub with no more than 1e7 to 1e9 Pa s, 1e-45 to 1e-42 of hbar/s^3, by the waves of merging black holes and by the pulsar of L5; so the vacuum flows without friction or not at all"
- Q1727: "the walls may have no pull of their own, as the films of soap have: less than 1e-77 of hbar c/s^3, or the foam would be stiff and gravity's waves would show it"
- Q1728: "and the voxels may not jiggle for real: at random, with no more memory than the time to cross their own width, faster than 1e-9 to 1e-6 m/s the empty sky would glow in gamma rays; an electron at rest would even then be kicked less than once in 1e40 years"

**An arrangement that does not last**

- Q1729: "fog needs a pattern that lasts: on an exactly solved ring of ten places with a two-way swap at each, of strength 0.2, the run to the left and the run to the right are split by frozen swaps on every one of 100 rings, by 0.1 to 0.4 of the hop on the average, and by trembling ones on none, to rounding; the electron keeps more than 0.9 of itself in one level as long as its energy is less than the swaps' own quantum 2J, and spreads over many when it is more"
- Q1730: "so a foam that trembles at more than 3.7 PeV, once in 1e6 to 1e7 of a voxel's beats at 3.5e-29 m and once in 1e12 to 1e13 at the Planck length, makes no fog for any light or electron seen so far"

**Near a mass**

- Q1731: "the electron and light share one slow-down where there are more voxels and each runs slower: on a foam of 500 or more bubbles with a sag u worked in, light's lowest levels split by 0.50 and the electron's by 0.71 of u to either side, each within 5 per cent and their ratio within 3; how the extra bubbles are packed makes no difference; the electron's rest rate reads the pace alone, its top speed the pace and the crowd"

## 7. Energy ledger to be filled in

(a) One swap: what goes in on the way, what is stored at the hump, what comes back. (b) A foam wound up by a turning Earth. (c) A pulsar whose drift rubs. (d) A jiggling foam. (e) An electron in flight over a trembling foam, below and above the swaps' quantum.

## 8. Known or expected by head, or from print, before this note was fixed

- **Identities or arithmetic:** Q1717, Q1719, Q1720, Q1725, Q1726, Q1727, Q1730, and the 0.50 and 0.71 of Q1731, which are the standard theory's for one slow-down. That the mean turn in Q1718 is half the curl follows from evenness in all directions. Only its size on 1,000 bubbles is open.
- **Q1721.** The square is that of a three-sided face that shrinks. The other lane has written, by head, that both rules pass smoothly between bubbles and that with the second tie they pass smoothly between four-port voxels as well.
- **Q1722.** *By head* 0.03 for the share misplaced.
- **Q1723.** *By head:* the level goes as $\sqrt{K/C}$ with $C\propto$ width squared and $K\propto$ width. The hump comes from a contact so small that one whole line on it costs more than the wave's quantum, as in the [Coulomb blockade](https://en.wikipedia.org/wiki/Coulomb_blockade) of small junctions. By head it is 4 to 5 beats high at 0.12. I have not worked it.
- **Q1728.** *By head* some $4\times10^{-8}$ m/s, from the standard formula for pairs of quanta made by a wave of the metric, whose constant for light I take from memory.
- **Q1729.** That the lowest state of the whole is the same after a shift, and so can not scatter, is *standard*. The sizes on the ring are mine, by head.
- **So the risk lies in** Q1722 to Q1724, in the seamlessness of Q1721 on real foams, in the sharpness of Q1729, and in whether Q1731 comes out on a net with no order.

## 9. Not asked here

The net frozen as it fell, and one new voxel: the other lane. What makes the arrangement tremble, and with what inertia. Whether the walls' own noise freezes the foam into a crystal. What keeps the electron's weight small once the second tie is there. Exclusion, two electrons at once, quarks. Anything about the inside of a voxel.
