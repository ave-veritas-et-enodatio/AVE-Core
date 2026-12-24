# An odd port forming in one place does not form an electron: it makes no charge and holds none at any strength, and a wide one could hold a charge only in a medium so soft that atoms would show it

**Date:** 2026-12-24, 15:01Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, un-audited. Paper only: levels of a fixed net with one place changed, static sums over the filled sea, one static self-consistent pattern, comparison with published measurements. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_an-odd-port-forming-in-one-place-on-the-even-medium-does-that-form-an-electron-definitions-and-tests_prereg.md`
Prereg-commit: `c2e3a05104aa54e191d378ca2f19492ce1fb128f`

**Tags.** *Kind:* a change in the medium at one place, and a unit of charge near it. *Where:* one port, then a region as wide as the electron. *How fast:* at the electron's rest rate. *How strong:* the port's change is of any size; the wide one is a small signal. *Depends on our net:* the figures do, the reasons mostly do not.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Dials, all set by hand:** those of the even medium; how odd the port is; how stiff the medium is against being made odd.

*Grant*, typed, 14:41Z: "Or is the odd port forming what forms an electron?" and "Balanced to begin with then something causes that". A question and an idea, not a ruling.

## 1. In short

- **No, not on this medium.** An odd port forming puts no charge anywhere. The filled sea keeps exactly two units on every voxel, whatever the ports are.
- **It does not hold a charge either.** One port, or all four ports of one voxel, was tried at every strength from shut to ten times open. None makes a place where a charge weighs less than it does when free.
- **Its energy is counted in hops.** Making one port odd changes the sea's energy by about a hop, which is some $4\times10^{14}$ electrons at the coarsest grain. Part of that has a surprising sign: past the steady pull, the sea *gains* when a port goes odd, either way. So the ports need a stiffness of their own to stay alike, and the full cost of an odd port is that stiffness less the sea's part.
- **Spread wide, it can hold a charge, but only in a medium that measurement rules out.** The balance would have to give way at a stiffness under $2.3\times10^{-32}$ hop a voxel. Two charges in such a medium would pull on each other so hard that positronium's lowest level would move by $1.1\times10^{8}$ MHz, where it is known to about 3.
- **What survives of the idea is in the signal and not in the port.** Where an electron is, the ports and the store do not balance, and what is left over is its rest rate. When it moves, its four ports carry unequal amounts. The hardware stays even throughout.

## 2. The frozen lines

- Frozen (Q133): "charge: with ports of any strengths from 0 to 10 anywhere, the filled sea keeps exactly two units on every voxel, so an odd port forming does not form a charge" **Holds** (*bookkeeping*), to $10^{-14}$, in twelve blocks of 54 voxels with every port at random.
- Frozen (Q134): "holding, in one place: for one port, and for all four ports of one voxel alike, at strengths from 0 to 10 and swaps of 1, 1.5 and 3, a charge is held only within a window of strengths whose width falls in proportion to the leftover, so at the electron's rest rate it is held only at a strength set to about a part in 1e14, or not at all" **Holds,** by its last words: not at all. No strength holds a charge, in any of 24 cases.
- Frozen (Q135): "cost, in one place: the sea's part of the cost of one odd port, with the steady pull taken out, is more than 0.001 (p-1)^2 hops in size for every strength from 0 to 10, so an odd port as light as an electron is odd by less than 1e-5 at a grain of 5e-28 m, and holds nothing" **Holds.** Between 0.21 and 2.04 in size, and of the sign that favors an odd port.
- Frozen (Q136): "a wide hollow: the balance gives way enough round a unit of charge to hold it at less than its free weight only if the stiffness against losing balance is under 1e-30 hop a voxel, at a swap of 1.5 and a grain of 5e-28 m, while the sea's own part of that stiffness is over 0.001 hop a voxel in size" **Holds.** Under $2.3\times10^{-32}$ hop a voxel, against a sea's part of 0.18 to 0.21.
- Frozen (Q137): "two charges: that same softness would draw an electron and a positron together where they touch, so that the lowest level of positronium moves by more than a thousand times what measurement allows" **Holds.** By $1.1\times10^{8}$ MHz, some $3\times10^{7}$ times.
- Frozen (Q138): "direction: an odd port marks one of four directions, so an electron made of it comes in four alike kinds, which atoms rule out, unless the kinds turn into each other fast enough to part them by 100 GeV" **Holds** (*bookkeeping*).
- Frozen (Q139): "in the wave: at rest an electron's four ports bring in alike, and in motion they bring in unequal amounts by its momentum along each port, so an odd port in the signal is the electron's motion and not the electron" **Holds** (*bookkeeping*).

All seven hold, and each of them goes against the idea. Three are *bookkeeping* (Q133, Q138, Q139). **Q134, Q136 and Q137 were the real tests.** Q134 holds by its last words: not at all. By head I had expected one special strength, and there is none. My guess for the stiffness in Q136 was four times too high.

## 3. The figures

**One place.** At swaps of 1, 1.5 and 3, and leftovers of 0.2 down to 0.025 hop: 24 cases, no level in the gap in any. Seen another way, the strengths at which a level could appear come out negative or complex: about -17 for one port at a swap of 1, and pairs of complex numbers for the rest.

| Swap | 1 | 1.5 | 3 |
|---|---|---|---|
| steady pull of the sea on one port, hops | -1.12 | -1.97 | -4.63 |
| shutting one port costs the sea, hops | 0.63 | 1.11 | 2.59 |
| opening one port to twice gives the sea, hops | 1.55 | 2.66 | 6.14 |
| past the steady pull, over $(p-1)^2$, near even | -0.47 | -0.78 | -1.78 |
| the same, at ten times open | -0.21 | -0.30 | -0.59 |

- *Check:* a closed block of 128 voxels gives -1.94 for the pull and -6.35 hops for a port at three times, against -1.97 and -6.38 in the endless net, at a swap of 1.5.
- **So a port has to be stiffer than about 0.9 to 3.6 hops on its own account** ($\tfrac12K(p-1)^2$, by the swap), or the even medium does not stay even. *Lead, not worked:* if it were just short of that, ports would go odd everywhere at once and not in one place. That is the ripple of section 9AC of the living document.
- **An odd port as light as the electron** is odd by a part in $10^{7}$ or less, unless its own stiffness cancels the sea's part very finely.

**One voxel's store instead of a port** (*added after*). If the voxel's own store is changed, one special change does hold a level: -4.6, -5.9 and -9.8 hops at the three swaps, which turns the voxel inside out. A charge is held only within a window about 5 to 6.5 times the leftover. At the electron's rest rate the store would have
to be right to a part in $4\times10^{14}$. This is the window I had looked for at a port. It costs the sea 4.6 to 6.0 hops.

**Spread wide.** The charge pulls the balance toward nought round itself, and the hollow it makes holds it. Patterns of this kind exist only for a pull above 46 (in the electron's own units). They weigh less than a free electron from 56 up.

| Level, share of the free rest energy | 0.95 | 0.85 | 0.8 | 0.7 | 0.5 |
|---|---|---|---|---|---|
| pull needed | 47 | 56 | 69 | 111 | 384 |
| level and cost together | 1.026 | 1.000 | 0.968 | 0.883 | 0.663 |
| width, in the electron's own lengths | 3.6 | 2.5 | 2.3 | 2.3 | 2.6 |

- *Check:* the least pull falls at a level near 0.94, as published for this problem (Soler's), 0.936.
- **How soft that is.** At a swap of 1.5 and a grain of $5\times10^{-28}$ m the stiffness against losing balance has to be under $2.3\times10^{-32}$ hop a voxel. The sea's own part is -0.18 to -0.21 hop a voxel, of the sign that *favors* losing balance. The rest of the medium would have to cancel that to a part in $10^{31}$.
- **What it would do to atoms.** The same softness pulls an electron and a positron together where they touch. Positronium's lowest level moves by 0.44 eV. *Assumed:* the balance answers at once and only where the charge is. One that answers with a delay or over a distance is not worked; that is a further wave, with a dial for its rest rate.

**Direction** (*bookkeeping*). The four choices of odd port give the same figures to $10^{-8}$, so an electron made of one would come in four alike kinds.

**In the wave.** At rest each of the four ports brings in 1.0000 of the four that the store needs. In motion, the current through each is the electron's momentum along that port, times one number, alike for the four to a part in $10^5$.

## 4. How his sentence reads now

"Balanced to begin with then something causes that": in this medium empty space sits a very little off balance everywhere, and that is what gives a charge its rest energy. What causes an electron is enough energy in one place, twice the rest energy, to lift one unit out of the filled sea. It leaves a positron behind, and no port has to
change. *That is the standard picture, and this medium has it.* What it does not have is a reason for the size of the leftover.

## 5. What this closes and what it leaves

- **Closed on this medium:** one port, or one voxel's four ports, made odd, as the electron. The wide form, for a balance that answers at once and on the spot.
- **It joins the earlier locks.** One voxel changed is heavy, and what is light is the wave.
- **Still open, and now the main debt:** what holds the balance. The last step found that the charge's own field moves it by a hundredth of a hop, and this one that the sea pushes it too.
- **A lead on that** (*standard* in kind, from memory, not looked up; *by head*, not worked): give each voxel a depth, several layers from its face to its core. The left form can then live at the face and the right form at the core. The leftover is what leaks through from one to the other, and it falls by a fixed factor with each layer. A small
  weight would then need no fine trim, only depth, and the charge's own field could not undo it. It fits his seat and surround. It would add a number of layers to what is put in.

## 6. What this does not show

- That nothing else in the medium changes where an electron is.
- A balance that answers with a wave of its own.
- The sea's answer to the wide hollow beyond its part in the stiffness.

## 7. Sources

From the branch:

- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:20: "Nothing holds the balance."
- `research/2026-12-24_a-lock-of-one-voxel-can-never-be-the-electron-its-cost-cannot-be-paid-screened-or-pushed-lightly-and-a-2-3-round-its-ports-only-adds-to-it_result.md`:90: "A lock of one voxel is closed as a candidate for the electron"
- `research/2026-12-24_with-the-ripple-put-in-one-medium-carries-the-form-of-the-whole-list-at-once-but-it-holds-four-electrons-where-nature-has-one-and-that-rules-it-out-as-it-stands_result.md`:18: "The medium holds four electrons, alike in every way, where nature has one."

Looked up on 2026-12-24, after the lines were fixed:

- Positronium, lowest two levels apart by 1233607216.4(3.2) MHz as measured, and theory within 2.4 of its errors: <https://arxiv.org/pdf/1507.07841>.
- The wide pattern, its least pull at 0.936 of the free rate: <https://arxiv.org/pdf/1707.01946>.

