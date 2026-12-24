# Four alike ports balanced against the voxel's own store: is there exactly one electron, with one speed in every direction and nothing set for it? Definitions and tests

**Date:** 2026-12-24, 14:45Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, numbered on from Q124. **None is worked by script at this commit; several are known by head, and section 4 says which.** Paper only: levels of a fixed net and their slopes and curvatures, second-order static sums, one static exchange sum, arithmetic. No engine,
nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* one unit of charge as a wave in a filled sea. *Where:* the bulk; the store is inside each voxel. *How fast:* at the electron's rest rate, and in motion. *How strong:* small signal. *Depends on our net:* **mostly no.** The way of balancing works on any net that is alike in its directions; the figures are for the four-port net, his working assumption.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the fine-structure constant, the electron's weight.
**Dials, all set by hand:** the difference between the voxel's two inside states; the strength of the steered swap, which is the charge's top speed; the exclusion sign; a sea half full.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

He chose, by a tap at 14:41Z: "Balance four ports against the store". What the choice said: on paper, each voxel is given two inside states, all four ports stay alike, and the check is for exactly one electron with one speed in every direction. A go-ahead for this step on paper and not a ruling.

*Grant*, typed, 14:41Z, just after: "Or is the odd port forming what forms an electron?" and "Balanced to begin with then something causes that". An idea, not a ruling: empty space even everywhere, and an electron where something has made a port odd. **It comes next, on this medium,** and it is not tested by the lines below.

Why this step: one odd port on every voxel gave one electron and marked an axis in space.

## 2. The medium

*Standard* in kind (Wilson's way of putting one electron on a net, from memory, not looked up). The four-port net, all ports alike. Each voxel can hold the charge in two inside states, each with its two spins:

- **a plain state,** unchanged in a mirror, and **a turned state,** which changes sign in a mirror. The first sits at $+M$ and the second at $-M$, in plain hops.
- **A plain hop** through any port keeps the inside state: strength $-1$ for the plain state, $+1$ for the turned one.
- **A steered swap** through any port changes the inside state, and the spin steers it: $i\,s\,\sigma\cdot\hat e$, where $\hat e$ points from the voxel the charge comes to, toward the one it comes from. The rule is the same at every voxel and every port.
- The sea is half full: two units a voxel.

**The same thing said with hands** (*by head*). Take the sum and the difference of the two inside states. They are each other's mirror image: a left form and a right form of the voxel. A charge that keeps its hand is steered by its spin as it goes through a port, the two hands in opposite senses. $M$ is the rate at which the voxel itself
turns one hand into the other, and a plain hop does that too, through a port. So this is the pair of waves of opposite hand with a small link between them (section 9G of the living document), and the link is what is left of the voxel's own flip after the four ports have taken their share.

**One electron** means: at the balance the sea's top and the next level meet at one place only in the whole repeat, with four levels there; off it two are above and two below, and nothing else is near.

## 3. His Kirchhoff picture, moved

*By head.* For the wave in step at every voxel, each of the four ports brings in 1 and the four together bring in 4. The voxel's own store turns over at $M$. At $M=4$ the ports bring in exactly what the store turns over and nothing is left for a rate of its own. Off the balance the leftover, $M-4$, is the rest rate. No
port is singled out, so no direction is. *Kirchhoff's law with the store counted holds at any $M$ (bookkeeping).*

## 4. Known by head before this note was fixed

- **The count.** Write $S$ for the sum of the four port phases and $V$ for the same sum with each phase times its port's direction. The product of the two nearest levels' sizes, squared, works out to $M^4-2aM^2+|S^2-s^2V\cdot V|^2$ with $a=|S|^2-s^2|V|^2$. It vanishes only where $V$ is a real multiple of $S$ and $M^2=a$.
  That leaves two kinds of place: the middle of the repeat, at $M=4$; and four places on its faces, at $M=2\sqrt{1-s^2}$, which is below 4. So for $M$ above that, at any $s$, there is one meeting and it is at the middle. Q125 can hardly fail.
- **Rest, inertia, magnet.** Rest energy $R=M-4$; top speed $\tfrac43 s$ hops times $d$; energy over inertia times speed squared $1+\tfrac34R/s^2$; half of $g$ its inverse. The middle of the repeat keeps every turn and mirror of the cube, so evenness costs nothing. Q126 and Q127 can hardly fail, and nor can the first part of Q129.
- **Levels come in pairs,** up and down by the same amount, so electron and positron are alike.
- **Fast motion.** Along a cube axis everything can be written out: light and the electron share one curve, and the electron has $16(1-\cos)^2$ on top, from the plain hop. So there a fast electron is always ahead of light, by $1/8s^2$ of the square of momentum times the grain. The electron of the last list was behind light. A
  charge that outruns light sheds light until it no longer does. So I expect Q130 to hold, and it is a mark against.
- **What holds the balance.** Nothing I can see. No symmetry is gained at $M=4$, so any part of the medium's own doing moves it. The size is not known; my guess is a hundredth of a hop times $s$.
- **Open:** the sizes in Q128 to Q131.

## 5. The lines, fixed before any is worked by script

- Q125: "the count: with the inside difference at four plain hops and steered swaps of 0.3, 1, 1.5 and 3, the sea's top meets the next level at exactly one place in the whole repeat, with four levels there"
- Q126: "rest and inertia: the rest energy is the inside difference less four hops, and rest energy over inertia times speed squared is 1 + 0.75R/s^2, the same in every direction, to 1e-6 with nothing set for it"
- Q127: "the magnet: half of g is 1/(1 + 0.75R/s^2) to 1e-6, for a field along a port, along a cube axis and along a face diagonal, for the electron and the positron alike"
- Q128: "nothing else light: at the balance, for those four swaps, every other place where the gap is least locally has levels at least one hop from the middle, which is more than 1e14 electrons at a grain of 5e-28 m"
- Q129: "light: the filled sea answers light alike in every direction, to 1e-6 for the electric answer and 1e-3 for the magnetic, with no hand to 1e-9; and the electric answer grows at each halving of the rest energy by one electron's worth, 2 alpha/(3 pi) times ln 2, to 10 per cent at the last halving worked"
- Q130: "fast motion: along a cube axis a fast electron is ahead of light at every strength of the swap, and for swaps from 0.5 to 3 that asks for a grain under 1e-30 m, from electrons of the energy the Crab nebula is known to hold"
- Q131: "what holds the balance: nothing; the charge's own steady field, by exchange with the filled sea at the measured alpha, moves the balance by more than a thousandth of a hop for swaps from 1 to 3, which is more than 1e11 times the electron's rest energy at a grain of 5e-28 m"
- Q132: "the background: the sea puts exactly two whole units on every voxel, alike on both kinds of voxel and with no spin, so no half unit is needed; and written with hands the medium is its own mirror image"

**What each outcome would show.** Q125 to Q129 holding: the first medium on the branch with one electron, no special direction and light free, with two of the last list's dials gone (the ripple and the further hop). Q130 holding: the grain has a ceiling from fast electrons and not only from light. Q131 holding: the electron's
weight can be set, and it is set against the medium's own pull by a very fine adjustment.

**What it cannot show.**

- Why a voxel would have two inside states of opposite kind. That is the new thing put in.
- Anything about the number of ports. The same way of balancing works on simple cubic with six.
- That the medium *chose* one electron. The balance is set by hand near one meeting out of several.

## 6. Sources

From the branch:

- `research/2026-12-24_one-odd-port-to-a-voxel-gives-exactly-one-electron-but-it-marks-an-axis-in-space-that-light-would-show-and-no-even-way-to-share-the-odd-ports-was-found_result.md`:89: "The plain way to an even balance is to set all four ports, alike, against something that has no direction."
- `research/2026-12-24_one-odd-port-to-a-voxel-gives-exactly-one-electron-but-it-marks-an-axis-in-space-that-light-would-show-and-no-even-way-to-share-the-odd-ports-was-found_result.md`:20: "It shows what the count asks for: the balance has to sit at the one place in the repeat that no direction can claim."
- `research/2026-12-24_with-the-ripple-put-in-one-medium-carries-the-form-of-the-whole-list-at-once-but-it-holds-four-electrons-where-nature-has-one-and-that-rules-it-out-as-it-stands_result.md`:67: "So the electron is always the slower."
- `research/2026-12-24_nothing-in-the-medium-sets-the-voxels-size-the-old-figure-is-a-right-ceiling-air-showers-lower-it-energy-is-the-better-handle-and-the-four-port-electron-needs-one-more-hop_result.md`:155: "Second-order term, either sign"

