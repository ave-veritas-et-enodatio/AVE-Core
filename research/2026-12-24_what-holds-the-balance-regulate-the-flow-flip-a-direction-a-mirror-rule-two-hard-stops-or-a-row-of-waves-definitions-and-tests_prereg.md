# What holds the balance: which kind of action could keep a voxel's ports and its store together? Definitions and tests

**Date:** 2026-12-24, 16:01Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Nine lines, numbered on from Q160. **None is worked by script at this commit; section 4 says what is known by head.** Paper only: levels of fixed nets, static sums over a filled sea, counting, arithmetic on measured limits. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* what sets the bias of the voxel's ports. *Where:* bulk, alike at every voxel. *How fast:* at rest, near one operating frequency. *How strong:* large signal at the voxel; the electron itself stays small signal. *Depends on our net:* the numbers do; the sorting should not.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, by a tap at 15:56Z on a card asking for the next step: "Find what holds the balance". A go-ahead for this step on paper, not a ruling.

*Grant*, typed, 15:57Z, of the port turned the wrong way: "Ah flipping direction is a different action than regulating flow, and could have hysterisis". An idea, not a ruling. It turns out to be the distinction this step needs, so the sorting below is built on it.

A colleague's notes on that idea, to be checked: a cycle with hysteresis loses energy, while an electron moves without loss, so a threshold may have to act when a pair is made and not at each step of its motion. And one opening alone was found not to latch.

## 2. The question made exact

The even medium has one electron when what the four ports bring in equals what the voxel's store turns over: 4 hops against $M$. The *leftover* $R=M-4$ is the electron's rest energy, about $1.7\times10^{-15}$ of a hop at a grain of $5\times10^{-28}$ m and a swap of 1. Its size is calibrated. **The question is not why it has that size. It is why it does not wander.** The charge's own steady field pushes it by 0.0077 to 0.0141 of a hop, some $10^{12}$ times
its size, and any squeeze of the net pushes it too.

## 3. Five kinds of action

1. **Regulate the flow.** Something reads the load on the voxel and pushes back in proportion, as a float valve or a feedback amplifier does. It always leaves an error: the push over one plus the gain.
2. **Flip a direction.** Something has two settings and nothing between, and needs a push past a threshold to change. A comparator with hysteresis is one. Below the threshold there is no error at all.
3. **A mirror rule.** At the operating frequency each mode of the hardware is exactly open or exactly shorted, so its echo comes back upright or upside down and never between.
4. **Two hard stops on one rail.** Store and ports each answer with a full plus or minus one, however strong the input, and the full value is the same for both.
5. **A row of waves side by side.** Each port carries several waves in a row. A wave of one hand steps only up the row, and one of the other hand only down. The electron's two hands then sit at opposite ends. This says what passes the ports, and nothing of how the inside is made.

**The row, exactly.** $n$ copies of the even medium, each with $M'+1$ in place of $M$. Between neighbors in the row: $-\tau_z(1\mp\tau_x)/2$ up and down, with $\tau_z$ the two inside states and $\tau_x$ the hand. *Standard in kind* (Kaplan's walls, from memory).

**The two stops, exactly.** $H=\mathrm{sign}(h_s)+\mathrm{sign}(h_p)$. Here $h_s=\tau_z$ is the store alone and $h_p$ is the even medium at $M'$, in which the ports outweigh the store. *Standard in kind* (Neuberger's operator, from memory).

Swap 1 and $M'=3.3$ unless said. I have not looked whether the medium at 3.3 has another meeting on the way down from 4. If it has, Q165 and Q167 fail.

## 4. Known by head before this note was fixed

- **A regulator needs a gauge that reads nought at the balance.** I expect the sea has none that can be read on one voxel.
- **The mirror rule cannot give one electron.** Count how the hardware's waves come back when the net is turned inside out about a contact. The eight places in the repeat that this leaves alone are tied together by the count. I worked by hand that one electron alone does not fit, and that four do.
- **Two stops on one rail are exact** at the middle of the repeat, since plus one and minus one add to nought. If the rails differ, the difference is the leftover.
- **In the row the leftover falls by $M'-3$, so 0.3, for each wave added,** with no field put in. What the charge's field does to it is not known.
- **The filled sea is itself a hard stop:** each level holds one unit or none. That is exclusion. So one part might do both jobs. I do not expect it to be exact, since a push between charges falls off with distance.
- **Measured limits used, from memory and to be looked up afterwards:** the electron's weight against the proton's follows the Sun's potential over the year alike to about $10^{-6}$ or better of the potential's own change; free electrons have been seen to answer pushes of about $10^{-11}$ eV a meter.

## 5. The lines, fixed before any is worked by script

- Q161: "no gauge: the difference in load between the voxel's two inside states goes through the balance smoothly, bending by less than a tenth of its own change between leftovers of -0.05 and 0.05 hop, and its value at the balance is neither nought nor the same for swaps of 1, 1.5 and 3, differing by more than 0.1 unit, so a law that reads the load has no mark for the balance and must be given one"
- Q162: "regulating against flipping: to hold the leftover to a hundredth of itself against the charge's own field a regulator needs a loop gain over 1e14 and a set point as exact, while a soft stop of the form tanh with its input a hop from the middle needs a gain between 16 and 19 to leave a leftover of the electron's size"
- Q163: "the squeeze: if the ports and the store are separate hardware, a squeeze has to change both alike to better than a part in 1e20, by the yearly test of the electron's weight in the Sun's potential at a limit of 1e-6, while for the row the same test asks a part in 1e10 to 1e8"
- Q164: "the mirror rule: a voxel whose ports each pass one two-part wave and whose every mode is exactly open or shorted has all eight modes standing in step and never four; and with any number of waves on voxels, contacts and holes the electrons at the eight places left alone by turning the net inside out number at least four, never one"
- Q165: "two hard stops on one rail: exactly one electron, its leftover nought to 1e-12 with no setting, for every M' from 3.1 to 3.9 in steps of 0.2 and swaps of 1, 1.5 and 3, with the four levels next to the middle more than 0.3 of the rail away at every other of the seven places; and if the rails differ by a small part the leftover is that part"
- Q166: "the reach of the stops: the hop that a hard stop makes falls off with distance by a fixed factor, below 1e-3 of the rail at six contact lengths, so the voxel answers its near neighbors only"
- Q167: "the row: with 2, 4, 6 and 8 waves in the row there is one electron, and with the charge's own steady field put in the leftover still falls by a factor between 0.2 and 0.4 for each wave added, so that 25 to 35 waves reach the electron's weight"
- Q168: "exclusion as the stop: a hop made by exchange with two filled seas, one of the store's kind and one of the ports' kind, balances exactly only if the exchange is alike at all distances; if it acts on one voxel only, or falls as one over distance, the leftover is over a hundredth of the rail"
- Q169: "his flip and a moving charge: a threshold or a loss at each contact that a moving electron crosses is under 1e-30 eV at a grain of 5e-28 m, against a hop of about 3e20 eV, so flips made in motion have neither, and hysteresis can only sit in the making of a pair or in a setting that stays put while the charge goes by"

**What each outcome would show.** Q161 failing: the medium could find the balance by itself, and a regulator would do. Q164 failing: hardware alone could hold one electron exactly. Q165 failing: the last hope of an exact hold on one voxel is gone. Q167 failing by a floor: the charge's own field undoes the row, and nothing on this list holds. Q168 failing: exclusion and the balance would be one thing.

**What cannot fail.** Q162 and the last part of Q165 are arithmetic. Q169 is arithmetic on a measured limit.

**What it cannot show.** Why a medium would have a stop, a rail or a row. A pass says what the unknown part has to do, not that it does it.

## 6. Sources

From the branch and from the older work:

- `research/2026-12-24_four-alike-ports-balanced-against-the-voxels-own-store-give-one-electron-even-in-every-direction-with-light-free-but-the-voxel-needs-two-inside-states-and-nothing-holds-the-balance_result.md`:20: "Nothing holds the balance."
- `research/2026-12-24_the-voxel-as-a-black-box-open-to-one-mode-and-shorted-to-another-at-one-frequency-gives-exactly-one-electron-whatever-is-inside-and-nothing-at-small-signal-holds-the-balance_result.md`:75: "So whatever holds the balance is in the nonlinear part"
- `research/2026-12-24_defects-in-a-four-port-net-no-missing-voxel-slip-or-whirl-is-the-electron-but-a-port-turned-the-wrong-way-makes-a-pair-of-opposite-whole-charges-heavy-until-shared-over-the-net_result.md`:18: "A port turned the wrong way is the right kind of defect."
- `research/2026-12-24_is-it-the-surface-that-fills-in-kind-yes-at-one-grain-a-whole-turn-kept-inside-holds-the-cells-openings-at-or-past-their-level-with-no-supply-one-opening-alone-does-not-latch-not-yet-the-electron_result.md`:28: "One opening alone does not latch."
- `manuscript/ave-kb/common/substrate-hysteresis-index.md`:25: "= dissipated energy per cycle"

