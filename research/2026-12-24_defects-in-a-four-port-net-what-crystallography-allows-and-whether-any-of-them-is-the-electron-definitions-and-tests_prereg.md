# Defects in a four-port net: what crystallography allows, and whether any of them is the electron. Definitions and tests

**Date:** 2026-12-24, 15:26Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Seven lines, numbered on from Q147. **None is worked by script at this commit; section 4 says what is known by head.** Paper only: counts, static springs, levels of fixed nets, static sums, arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* faults in an otherwise perfect net, of its places or of a rule at its ports. *Where:* one voxel, one line or one sheet; the fields round them reach far. *How fast:* at rest. *How strong:* large at the defect, small signal far from it. *Depends on our net:* the lengths and the four ports do; the sorting does not.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Dials:** how much a contact's hop changes with its length; the net's springs.
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Corpus*: the older AVE text. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, spoken, machine-transcribed, 15:10Z: "Is there anything from crystallography we could be using here? Around like how defects form in a lattice?" And 15:11Z: "Yes, but I don't want to let go of the crystallography insight either. It seems like that's incredibly useful. Context. And we also need to keep our framing here that if the vacuum is a medium, a physical material, then it's a special
material that everything else is derived from."

Also recorded as his words that morning, in speech and not checked: "a self-sustaining whirling wave that is surrounding one or more voxels and is difficult to" break, or "just a loop in the electromagnetic lattice portion itself", "only on the surfaces of some voxels".

None is a ruling. **The older work already leans on this.** Its second axiom says that charge *is* a dislocation in the net, with a slip of one $\ell_{node}$. So the question tests a sentence of the corpus as well.

**What may be borrowed:** symmetry, counting, elasticity. Nothing that rests on atoms or electrons being there.

## 2. The three families

- **Defects of place.** A voxel is missing or extra; a line round which the net has slipped by one repeat (a dislocation) or is turned (a disclination); a sheet across which the layers are stacked the wrong way.
- **Defects of a rule.** All voxels are in place, but a rule at the ports is broken somewhere. The rule here is his Kirchhoff law: what flows into a voxel flows out. Its known relative in crystals is ice, where each site has four links with two protons near and two far, and one link turned the wrong way leaves two faulty sites (*standard, from memory*).

- **Whirls.** Nothing is missing and no rule is broken, but something goes round a closed ring: a flow through the contacts, or a turn of phase. This is his loop, in the graph of contacts and not in the graph of voxels.

The branch has met the second family without the name: the count on the spheres, which stood as the charge since 22 December, is a breach of that rule.

## 3. What a defect has to do to be the electron

It has to carry a whole number, of either sign, that can be read off on a closed surface round it. It has to be made only in opposite pairs that weigh alike. Two of them have to act on each other as one over distance. It has to move freely every way, weigh $10^{-15}$ of a hop at the coarsest grain, and have spin one-half.

## 4. Known by head before this note was fixed

- **No defect of place carries such a number** (*standard*). What a crystal can miscount round a closed *loop* is a slip, with a length and a direction, so slips live on lines, and the lines cannot end. Round a closed *surface* nothing can be miscounted but the number of voxels.
- **A slip of one contact length does not fit** the four-port net or our three-port net: one contact away sits a voxel of the other kind, turned otherwise. The least slip of the four-port net is $\sqrt{8/3}$ contact lengths.
- **A closed loop of slip line carries no number** and can shrink away.
- **Turning one port round breaks the flow rule at both its ends,** once each way. That is a pair, and it is his idea of an odd port, read as a flow and not as a strength: "3 ports map to 1? Like Kirchhoff current law" is the picture of one such voxel, three in and one out.
- **A whirl breaks no rule,** since what comes into each voxel of the ring goes out again. So it has no charge. What is counted is where a line of flow *ends* (a charge) or where a line of whirl ends (a pole), not a loop that closes on itself. Earlier results on this branch agree: the spinning ring, the coat with a break in it and the knotted (2,3) all needed something else to hold them.
- **The two breaches weigh alike,** since turning every flow round exchanges them. A missing and an extra voxel have no such mirror, and an extra voxel finds no free port.
- **Cutting out one voxel costs the sea 2.3 hops** at a swap of 1, from the last step but one.
- **The electron at rest does not feel a slip.** It sits where all voxels swing in step, so a shift by a repeat leaves it in step. The black box's two conditions seem to give exactly one electron on *any* net with straight contacts on which every port is mated.
- **Strain does reach it.** Near a slip line the net is squeezed by about its slip over the distance. Hop over grain is $\hbar c$ over length, so the pull is a fixed number times $\hbar c$ over distance, whatever the grain is. My figure is 0.16 when a contact's hop falls in proportion to its length.
- **Open:** what a stacking fault costs; the breach's field energy on this net; whether the elastic force falls as fast as I say; whether the count of one survives on other nets.

## 5. The lines, fixed before any is worked by script

- Q148: "slips: the least slip that carries the four-port net into itself is 1.633 contact lengths, in 12 directions, and the least on our three-port net is 2.449, so on neither can a dislocation have a slip of one contact length, and none can be a point that carries a whole number"
- Q149: "force: in a four-port net of springs two missing voxels act on each other through the strain with an energy that falls at least sevenfold for each doubling of distance, along each of three directions, while two breaches of the flow rule act with an energy that falls twofold to 5 per cent"
- Q150: "breaches: with one unit of flow on every contact and two in and two out at every voxel, turning one port round leaves exactly two faulty voxels, one with three in and one out and one with one in and three out; turning further ports carries them any distance apart with every voxel between them in order; and on the three-port net no voxel can be in order at all"
- Q151: "cost: a stacking fault costs the sea less than a tenth of a hop for each voxel in it; a breach standing still costs in its field alone between 0.001 and 0.05 of a hop, which is over 1e11 electrons at a grain of 5e-28 m; so none of them is light while it stands at one place"
- Q152: "the electron and the net's faults: with the common mode open and the half mode shorted there are exactly four solutions, one electron, on the hexagonal stacking, on ten random stackings, on a net with two opposite screw slips, on the simple cubic net and on our three-port net; and fewer than four when one voxel is missing and its neighbors' ports are left open"
- Q153: "strain: round an edge slip line the electron is pulled as a strength times hbar c over distance, and with a hop that falls in proportion to a contact's length and squeeze stiffness twice shear stiffness that strength is over ten times alpha at any grain, so a slip line passing an atom would pull its electron harder than the nucleus does"
- Q154: "whirls: a flow round any closed ring of contacts obeys the flow rule at every voxel and so has no charge, and on a closed block of 128 voxels every such loop that does not go right round the block is a sum of six-contact rings, each of which can be undone by itself with no rule broken, so no whole number protects a whirl"

**What each outcome would show.** Q149 failing on the slow side: a missing voxel could act like a charge. Q148 failing: the axiom's slip would fit. Q150 holding: his odd port does form an electron-like pair, in the flow and not in the strength. Q154 failing: a loop would be protected by a count, and his whirling wave would be a real candidate. Q152 failing: the count of one is tied to our crystal. Q153 holding: the vacuum has to be a nearly faultless crystal, or not a crystal at all.

**What it cannot show.** Spin one-half and exclusion are in none of the three families as they stand here; they stay put in, and are the step after this one, at his word (15:25Z: "Okay, let's pursue this same analysis, but for these", of exclusion and spin as black boxes). Nor what makes the vacuum keep the flow rule.

## 6. Sources

From the branch and from the older work:

- `manuscript/ave-kb/common/axiom-register.md`:159: "the Burgers vector is $\ell_{node}$"
- `manuscript/ave-kb/vol2/appendices/app-b-paradoxes/peierls-nabarro-paradox.md`:12: "This paradox assumes the vacuum substrate is a cold, rigid, periodic crystal."
- `research/2026-12-21_vacuum-voxel-hardware-requirements_note.md`:210: "which winding numbers exist depends on what each cell's state looks like"
- `research/2026-12-22_contact-pattern-medium-whole-turns-and-h_result.md`:44: "The count on the spheres is ADMITTED."
- `research/2026-12-24_the-voxel-as-a-black-box-open-to-one-mode-and-shorted-to-another-at-one-frequency-gives-exactly-one-electron-whatever-is-inside-and-nothing-at-small-signal-holds-the-balance_result.md`:19: "Then there is exactly one electron, alike in every direction, whatever is inside."
- `research/2026-12-24_an-odd-port-forming-in-one-place-does-not-form-an-electron-it-makes-no-charge-and-holds-none-and-a-wide-one-holds-a-charge-only-in-a-medium-so-soft-that-atoms-would-show-it_result.md`:21: "What survives of the idea is in the signal and not in the port."

