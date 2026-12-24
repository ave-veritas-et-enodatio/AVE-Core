# Does a loaded port open or choke? Volume 9's own equations put to the question the ripple left open: definitions and tests

**Date:** 2026-12-24, 08:10Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Eight lines, numbered on from Q98. **None is worked at this commit.** Paper only: reading, sums over the levels of a fixed net, second-order answers of a filled sea, arithmetic. No engine, nothing stepped in time, no file on
`main` edited, no claim minted.

**Tags.** *Kind:* how a port's strength changes with what loads it. *Where:* every port of the bulk alike. *How fast:* the port follows at once. *How strong:* the vacuum's own jitter, large signal at the grain. *Depends on our net:* the four-port net with half a turn through every six-ring, a quarter full, his
working assumption.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the fine-structure constant through them. The electron's weight is not used.
**Dials:** none, if the levels sit at the grain's own scale (section 2). Where a level is moved as a dial, that is said.
**Labels.** *Grant*: his words. *Corpus*: printed there. *Standard*: textbook, from memory. *Mine*: un-audited. *Bookkeeping*: could not have failed.

---

## 1. What was asked

He chose, by a tap at 08:05Z on "Decide what a port does when the wave loads it hard": "Let Volume 9's equations decide". That is a go-ahead for this step on paper and not a ruling. Typed a few seconds before: "Like a float valve!" A float valve answers to the level beside it and not to the flow through it,
and can be built to open or to close as the level rises. So two things have to be told apart: **what loads the port, and which way it then goes.**

Why it matters: a ripple forms by itself if a port opens under what passes, by at least 0.69 per cent for each per cent. A port that chokes under what passes never makes one.

## 2. Definitions

**Flow:** the current through a port. **Level beside it:** the voltage across it.
**Load:** the mean square of either, over the square of its limit, as $A^2$ in the corpus's kernel $S=\sqrt{1-A^2}$. *Mine:* in the lowest state the mean of both is nought, so the load is the mean square of the jitter.
**The limits.** Volume 9 prints them for a grain of the electron's length. By his ruling that length is not the grain. *Mine:* here they are carried to the grain $d$ by their own formulas: $V_{snap}=\hbar c/(ed)$, $V_{yield}=\sqrt\alpha\,V_{snap}$, $I_{max}=ec/d$. At the electron's length these are the
printed 511 kV, 43.65 kV and 124.4 A. Every load is then a pure number, the same at any grain.
**A port's strength** is the hop it gives the charge's wave. Which part of the port sets it is not said in Volume 9 for this wave. So each printed law is read in the ways it allows:

| | printed law | loaded by | strength goes as | so a loaded port |
|---|---|---|---|---|
| a | the bond as drawn, inductor in series, $L_0/S$ | flow | its rate, $S^{1/2}$; or $1/L$, $S$ | chokes |
| b | the bond as drawn, capacitor to ground, $C_0/S$ | level | its rate, $S^{1/2}$ | chokes |
| c | the compliance in series with the bond, $C_0/S$, small-signal $C_0/S^3$ | level | $C$: $S^{-1}$, $S^{-3}$ | opens |
| d | the bond's admittance, $Y_0/\sqrt S$ | level | $S^{-1/2}$ | opens |
| e | the other inductor, $\mu_0S$ | flow | its rate, $S^{-1/2}$; or $1/L$, $S^{-1}$ | opens |

**The volume prints both senses.** Rows a and e are the same inductor with the kernel once below the line and once above it. This is recorded as a conflict and not edited.
**A pattern forms** when the sea's gain from a small change, with every port answering by its law and pushing back as energy asks, passes one.

## 3. Known, or worked by head, before this note was fixed

- The table's last column. It is reading and sign, and is not tested.
- The charge's own flow, two labels: a load of 0.65 on $I_{max}$. From the hop, $\tfrac{\sqrt3}2\hbar c/d$, and one contact's jitter. So the answer to its own flow is about 0.25 times the power of $1/S$ in the law. **Q102 is worked by head and can hardly fail.**
- The charge's own level across a port: about $10^{-4}$ of $V_{snap}^2$. Q100 can hardly fail.
- Light's jitter: about 0.02 of $V_{snap}^2$, 2 of $V_{yield}^2$ and 20 of $I_{max}^2$. Not worked on the net.
- Not known: Q101 for every period; **Q103, which is open and could fail either way;** Q106.

## 4. The lines, fixed before any is worked

- Q99: "light's own jitter, limits at the grain's scale: on each port the level's mean square is 0.01 to 0.05 of V_snap squared, so more than 1 of V_yield squared, and the current's mean square is more than 5 times I_max squared; so of the printed limits only V_snap leaves a port below its limit in an empty vacuum, whatever the grain"
- Q100: "the level beside it: the charge's own jitter puts less than 1e-3 of V_snap squared on a port; a compliance in series opens with it, in the chord form and in the small-signal form, but its answer is at least 100 times short of the least that makes any pattern"
- Q101: "the flow through it, by the inductor of chapter 10, L0/S, counting the charge's own flow only: the port chokes, and no pattern forms at any of the 64 periods, whether the strength goes as the port's rate or as one over its inductance"
- Q102: "the flow, by the inductor of chapter 7, mu0 S, counting the charge's own flow only: the port opens, and its answer to its own flow is between 0.1 and 0.3 where 0.69 is needed, so by its own flow alone no ripple forms"
- Q103: "the same inductor with the whole load counted, the part that goes with the charge on the two voxels too: the clean ripple is never the first pattern to form, at the limit as set or at any other"
- Q104: "the bond as Volume 9 draws it, inductor in series and capacitor to ground, both slowing under load as he ruled: a loaded port chokes, whichever of the two loads it"
- Q105: "a float valve needs a bias: every printed law answers alike to a load of either sign, so a port with no standing load has no first-order answer to the level beside it, and only the jitter can open it"
- Q106: "no dial is left: with the limits at the grain's scale every answer is a pure number, and none of the printed laws comes within 1 per cent of its threshold, so none of them gives a ripple of 1e-15 of the hop"

Q104 and Q105 are *bookkeeping*.

**What each outcome would show.** Q100 to Q103 holding: Volume 9, as printed, does not make the ripple, whichever way its laws are read. Q103 failing: one of its two inductors does, and which of the two is meant becomes the question to put to him. Q99 holding: two of the three limits cannot stand at the grain, and that is
a finding about the volume and not about the ripple.

**What it cannot show.** That the charge's hop follows a port's elements at all: that is an assumption of the whole step. Nor what a law that is not in the volume would do.

## 5. Sources

From the corpus and from the branch:

- `manuscript/vol_9_vacuum_datasheet/chapters/07_saturation_characteristics.tex`:55: "Inductor shorts (Meissner analog)"
- `manuscript/vol_9_vacuum_datasheet/chapters/07_saturation_characteristics.tex`:245: "Substrate-side $L_{eff} = L_0/S(A_0)$ on the magnetic branch"
- `manuscript/vol_9_vacuum_datasheet/chapters/10_magnetic_microrotational_characteristics.tex`:58: "keyed on the circulating current $I$"
- `manuscript/vol_9_vacuum_datasheet/chapters/03a_device_circuit_models.tex`:218: "the lumped series-$L$/shunt-$C$ section"
- `manuscript/vol_9_vacuum_datasheet/chapters/05_ac_electrical_characteristics.tex`:440: "probe on the series-bond compliance ($Z_{bulk}$) reads the A1 tangent $C_0/S^3$"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/vacuum-varactor-scatter-operator.md`:13: "varactor map $Y_{bond}=Y_0/\sqrt{S(A)}$ so that the assembled lattice operator"
- `manuscript/ave-kb/vol4/circuit-theory/ch1-vacuum-circuit-analysis/relativistic-inductor.md`:15: "I_{max} = \xi_{topo}\, c \approx 124.4"
- `research/2026-12-21_spherical-voxel-rulings-and-open-questions_note.md`:29: "Waves slow under strain: yes."
- `research/2026-12-24_a-standing-wave-can-make-the-ripple-by-itself-if-its-ports-open-where-it-is-strong-not-if-they-narrow-its-size-is-a-very-fine-dial-and-made-by-the-sea-alone-it-would-have-been-seen_result.md`:18: "a rise of 1 per cent in what passes must open the port by 0.69 per cent"

