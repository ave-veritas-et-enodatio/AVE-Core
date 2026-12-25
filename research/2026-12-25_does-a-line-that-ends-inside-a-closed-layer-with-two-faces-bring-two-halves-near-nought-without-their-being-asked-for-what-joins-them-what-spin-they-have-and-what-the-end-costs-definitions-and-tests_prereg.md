# Does a line that ends inside a closed layer with two faces bring two halves near nought without their being asked for? What joins them, what spin have they, and what does the end cost?

**Date:** 2026-12-25, 18:21Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Paper only: levels of fixed fields, counts and sums. No engine, nothing stepped in time, no file on `main` edited, no claim minted.
**Comes after:** `research/2026-12-25_what-stays-trapped-round-a-lines-end-is-an-atom-and-not-an-electron-a-trap-that-sits-at-nought-by-itself-needs-a-bias-with-three-numbers-and-ours-has-four-and-every-trap-that-stays-put-costs-far-more-than-an-electron-weighs_result.md`, commit `c35f36c`. Its section 7 says: with only a line's end put in, no wave near nought appears. This note asks what has to be put in to get two.
**Whose question.** *Grant* agreed at 18:11Z ("yes that sounds right") to the question that now leads the project, in the coordinator's words: "Why does a line's end have two halves that are almost isolated?" The coordinator asked this lane for a yes or a no, and "what had to be put in to get them". The closed layer is my pick and not *Grant's*.

**Tags.** *Kind:* waves on the two faces of a closed layer round a line's end. *Where:* local, on one voxel. *How fast:* standing waves, from nought up to the first rounds of a face. *How strong:* the wave is small signal; the lines and the change of the bias are large signal. *Depends on our net:* no, but for what is said of ports.
**Inputs.** Planck's constant; one top speed on both faces; the strength of the bias; 1/137 in Q1622 only. Ratios come out in units of the wave's own length in the layer, $\ell=\hbar v/M$, and of $\hbar v/a$, one round of a face of radius $a$.
**A trial, and Grant's to allow.** The layer has a depth. That says something of what is inside a voxel's boundary (question 46). It is put in here only to see what it would bring.

## 1. The thing itself

- **The wave** has two parts and runs at $v$. The bias gives it a rest rate $M$. In the layer the bias has the other sign. So each face, where the sign changes, holds waves that run along it with no rest rate (*standard*). On the two faces they turn the other way about their direction of motion. They are the two halves here.
- **The layer** is closed: it goes all round the voxel, with inner radius $a$, outer radius $b$ and thickness $w=b-a$.
- **The line** ends in the middle, and it is one that this wave feels as a turn: carried once round the line, the wave comes back with one whole turn of its phase. $N$ is the number of such lines. They cross both faces on their way out.
- **Near nought** means below a hundredth of $M$ and a tenth of the next rate, with nothing set closer than 1 part in 100.
- **The opening** in Q1620 is a round hole of radius $d$ in the layer, where the inner face goes over into the outer one.

By head, before any script: in the sort of wave that has no barrier the sums reduce to one dimension, and there the leak is $M e^{-w/\ell}$. Waves on a face of radius $a$ with $N$ lines through it have the rates $\sqrt{n(n+N)}\,\hbar v/a$, with $2n+N$ waves each, $n=0,1,2\ldots$ (*standard*). So $N$ of them sit at nought on each face.

## 2. The lines, fixed now

- (Q1615): "a closed round layer of 6 own lengths round an inner radius of 6, with no line inside, has no wave near nought: its lowest rates are one round of the outer and one of the inner face, to 5 per cent; with one line ending inside there are exactly two near nought, one on each face, and the next lie at the root of 2 of a round, to 5 per cent"
- (Q1616): "that is a count and not a matter of shape: on a cubic net, for 8 shells drawn at random with bumps of up to a fifth of their radius, strengths of the bias off by up to 30 per cent from place to place and lines that leave unevenly, no line gives none, one line two and two lines four, each time below a fifth of the next rate"
- (Q1617): "all that sit on the inner face have one hand and all on the outer face the other, to 1 part in 100, and turning the lines round swaps the two"
- (Q1618): "what joins them is what leaks through the layer: their rate is the bias times e to the minus thickness over own length, to 1 per cent for layers of 4 to 14 own lengths and inner radii of 3 to 100, whatever the radius; the electron's 2.9 parts in a million ask for 12.7 own lengths, 111 dB, and one per cent on the thickness moves the rate by 13 per cent"
- (Q1619): "with one line each of the two is single and has no spin, because the half unit in the field between the wave's charge and the line undoes the wave's own; with two lines each face holds a pair with half a unit of spin, so that the four are left up, left down, right up and right down"
- (Q1620): "an opening in the layer shorts the two halves: with the line spread evenly their rate is the opening's radius over twice the voxel's, in rounds of a face, to 10 per cent for openings of a thousandth to a tenth of the radius, so for an electron an opening would have to be under 1e-16 of the radius of a voxel 3.5e-29 m across; and if the line leaves by the opening nothing near nought is left at all, the lowest rate is over half a round"
- (Q1621): "the rate is not the weight here either: one line that ends inside costs the filled sea of each face 0.265 of a round, two lines 0.673, as in print and by my own sum to 1 per cent; on a voxel 3.5e-29 m across, with light's speed on both faces, that is 1e16 electron weights within a factor of two"
- (Q1622): "a line of light's own kind does nothing of this for a wave that carries the electron's charge: it moves the lowest rates by one part in 137 of a round, brings nothing near nought, and it would take 120 to 150 such lines to do so"
- (Q1623): "without a layer the same line does the opposite of keeping two halves apart: in the one sort of wave that reaches the end a left half only runs in and a right half only runs out, so the end turns all of one into the other"
- (Q1624): "so the answer to the question that leads the project is: not from the end alone, and with a closed layer yes, but these two are not an electron's: with one line they have no spin, the inner one is shut in and can not run, and the whole is as heavy as a voxel's own level"

**What can hardly fail:** Q1615, Q1617, Q1619 and Q1623 follow from sums known in print, and the first half of Q1621. **What can:** Q1616 on a rough net, the 1 per cent and the "whatever the radius" in Q1618, the formula for the opening in Q1620, which I have by head only, and the range in Q1622.

## 3. How it will be worked

- Rates on round shells: the wave's equation along the radius, on a grid, for each sort of wave.
- The count on random shells: the full wave on a cubic net of 28 to 30 steps a side, with the line's turns laid on the contacts, and the lowest levels of the whole.
- The opening: the wave on the two faces joined at the rim, for each sort of wave round the axis.
- The seas: sums over all rates with and without the line, with a soft cut that is then let go.
- A second way for each main number, and published results where there are any.

## 4. What would say no to the picture

If Q1616 fails, two halves are a matter of the round shape and not of the line's end. If Q1618 fails, "almost isolated" is not the layer's doing. If Q1620 fails to the other side, ports may stay open. If Q1621 fails, an end on a voxel might be light after all.
