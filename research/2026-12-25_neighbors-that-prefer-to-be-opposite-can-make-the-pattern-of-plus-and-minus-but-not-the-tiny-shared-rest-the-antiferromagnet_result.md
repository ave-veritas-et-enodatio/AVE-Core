# Neighbors that prefer to be opposite can make the pattern of plus and minus, but not the tiny shared rest. The antiferromagnet. Result

**Date:** 2026-12-25, 21:49Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` · **Lane class:** result note, paper only, nobody else has checked it. Test note with ten lines (Q1668 to Q1677): commit `54753aa`. Scripts and outputs: `2026-12-23_spherical-voxel-working-scripts/afm/`.
**Whose ideas.** *Grant's,* typed on 2026-12-25: "Is it the mismatch we are looking for between the minus voxel and it's positive voxel neighbors? and the antiferromagnet view could drive this no? And if you zoom out, the mismatch could be a bulk property on average? meaning it would look slightly different at a single voxel view view how many voxels and electron would actually encompass?" and "would it be geared to do that? topological defined/locked into this behavior?" How strong, who supplies it and whether tilting can leave 1 part in 1e16 are the coordinator's questions.
**Outcome.** Seven of the ten lines hold (Q1668, Q1672 to Q1677). Three fail: the law in Q1669, the numbers in Q1670, one clause in Q1671.

## In short

1. **It can drive the pattern, and something has to.** The electron's own filled waves always want one sign everywhere (proof, and 200 of 200 patterns drawn at random). A preference of neighbors for opposite signs is the stiffness that the control loop lacked.
2. **It has to win one to two beats a voxel** at a swing of one beat, some 1,000 to 2,000 J a voxel at 3.5e-29 m, and with the square of the swing. Electric attraction is 110 to 690 times too weak. An exchange of hops, which is what drives real antiferromagnets, is of the right size up to a swing of about one beat.
3. **It does not make the tiny rest.** The better plus and minus mirror each other, the more exactly the rest is zero. What makes hematite lean is forbidden by the mirror in two of our four orders. In the other two it needs a law that differs between forward and backward in time.
4. **Zooming out is right.** On one voxel the shared mismatch lies 321 dB under the swing, lost in the voxel's own trembling. Over a patch of 4e-19 to 1.3e-18 m the two are even. Over an electron the mismatch stands 165 to 180 dB clear.
5. **Geared, or locked?** A count can lock the sum of all signs at exactly zero, also when plus and minus are unlike. The electron does not read that sum. What it reads can only be locked by a mirror.

## Words

**Swing:** how far plus lies above zero and minus below. **Beat:** 5.64e12 GeV, the rate at which light crosses one spacing $s$ (3.5e-29 m), Planck's constant is an input. A swing of one beat is a mix one depth across. **Size rest:** plus and minus differ in size. **Tilt:** they are not quite 180 degrees apart. **Labels:** both halves of the electron carry the same weak label here, or none. With nature's unlike labels a plus and minus swing carries the label itself, and the W's weight goes with its mean square, which does not cancel (purity note, and the independent check of the same day).

## 1. The filled waves want one sign (Q1668 holds)

Local rule, in every voxel. $H^2=p^2+\langle M^2\rangle+X$, and $X$ has nothing on the diagonal in the basis of plain waves. A square root is concave, so $\mathrm{Tr}\sqrt{H^2}\le\sum\sqrt{p^2+\langle M^2\rangle}$. The filled levels are minus half that trace. So at the same mean square of the swing one sign everywhere always lies lowest. 200 patterns at swings from 0.33 to 12.5 beats: no exception, the pattern lies 0.7 to 4.5 beats a voxel higher for every beat squared of swing.

In magnets' words: the electron's own waves are a ferromagnet's drive. An antiferromagnet has to beat them.

## 2. How strong the preference has to be (Q1669 fails in its law)

Two demands: the room of every voxel has to be held (else plus grows at the cost of minus), and the pattern has to lie under one sign everywhere. The first is the harder one.

| Order | Unlike wall a voxel | Has to win at one depth, small grids | Second-order formula, cut-offs 15 to 60 beats |
|---|---|---|---|
| K1 (Kelvin's foam, 8 unlike) | 1.73 s² | 1.2 to 1.6 beats per s² | 0.6 to 1.1 |
| K2 (Kelvin's foam, 10 unlike) | 1.36 s² | 1.1 to 1.5 | 0.5 to 1.2 |
| D (four-port net) | 3.45 s² | 1.1 | 0.5 to 1.2 |
| G (three-port net and mirror) | 1.07 s² | 1.2 to 2.0 | 0.3 to 1.2 |

At three depths it is 9 to 11 and at six 33 to 52 beats per s²: it goes with the square of the swing.

**What fails.** The line said $c\,m^2/w$, one over the wall's thickness $w$. That is wrong. From 0.2 to 0.8 s of thickness the need hardly changes. Most of it is not the wall's. It is what the filled waves win when the mean leaves zero, and that goes with the square of the pattern's wave number and the logarithm of the cut-off. G on grid 7 also fell outside the bracket (0.65 to 0.88 instead of 0.4 to 0.65).

In energy: one to two beats a voxel in the middle, 0.4 to 4 at the edges, that is 300 to 3,700 J a voxel at 3.5e-29 m.

## 3. Who could supply it (Q1670 fails in its numbers)

- **Opposite electric charges on neighbors:** 0.0031 to 0.0064 beats a voxel, 0.0017 to 0.0041 beats per s². Too weak by 110 to 690 times at one depth (the line said 100 to 300). It holds only mixes under a tenth of a depth. With whole charges it would take 10 to 26 on every voxel.
- **Exchange of hops:** two neighbors that hold one wave each lie lower if a wave can hop across and back, and that is allowed for opposite ones only. With a hop of one beat (what a top speed of $c$ asks for) and 8 hops for a second wave on one voxel it is worth 0.47 beats a window. That holds a swing up to 0.5 to 0.7 beats on D, 0.8 to 1.4 on K1, 1.1 to 1.9 on K2. So this is the one known drive of the right size. Its two inputs are the hop and the price of a second wave on a voxel. Real antiferromagnets run on it: 0.31 hops of ordering temperature at a price of 6 hops, in published runs on a cubic net.
- **Exchange works on an arrow that the wave carries with it.** For our plus and minus the arrow would be the sign of the tie between the two halves. That a hop feels it is put in, not shown.

## 4. What may be left over (Q1671 fails in one clause, Q1672 holds)

| | K1, K2 (exchange = shift by a voxel) | D, G (exchange = turning inside out) |
|---|---|---|
| Size rest | forbidden | forbidden |
| Tilt | forbidden | allowed, unless the law runs the same backward in time |
| Hematite's lean, force $D\sin(\varphi_i-\varphi_j)$ on every window | cancels, window against window | survives the exchange, gone if the law runs the same backward in time |

- 40 laws drawn at random for each order and each set of moves, on the real lists of neighbors: with the exchange kept, the size rest is zero to $10^{-7}$ of the swing, the reach of the search. The exceptions are 7 of the 80 laws for D and G that keep the exchange only. There the swing itself turned by about a quarter (55 to 113 degrees), the exchange was lost and up to 3 per cent stayed. With nothing kept, the rest is 0.4 to 1 per cent for an unevenness of 5 per cent. So without the mirror the rest is as large as the unevenness and not 1 part in 1e16.
- **What failed:** I had written that hematite's force can not work in any of our orders. On D and G it can. The exchange there turns places and angles round together, and the term comes back as it was. It would need $D$ = 1.8e-16 of the preference. In hematite itself the couplings are about a hundred times larger than $D$, and the lean is 0.055 degrees.
- **An outside field** tells plus from minus the same way everywhere. But the electron feels the field itself as well: by the purity of its halves (0.96 at one depth, 0.03 to 0.10 at twelve), in full if the field is a quarter turn off. So the field is the weight, and the pattern adds little. A field that carries the weak label grips a sign without a label only by its square, and a square does not know plus from minus.

So neither one leaves 1 part in 1e16 without that number being put in.

## 5. One voxel and the bulk (Q1675 holds)

*Grant's* sentence is right as it stands: the mismatch is a bulk property. At one voxel it is 9.1e-17 of a swing of one beat, that is −321 dB. A voxel's own trembling is 12 to 50 per cent. If every voxel trembles on its own, the average over $N$ voxels falls as $1/\sqrt N$, and what all share stays. They are even at 1.7e30 to 3e31 voxels. An electron covers 0.9 to 1.7e48. Trembling in step with the neighbors was left out. It would move the crossing, not the order of things.

![One voxel against an electron](2026-12-23_spherical-voxel-working-scripts/afm/out/zoom.png)

## 6. Is the neighbors' mismatch itself the weight? (Q1673, Q1674 hold)

It depends on how the electron runs.

- **Its wave is smooth over many voxels, both halves on every voxel** (our mixes so far). Then it reads only the shared rest.
- **It hops, and its two halves sit on opposite voxels.** Then *Grant's* first sentence holds to the letter: $E^2=\text{hop}^2+\text{swing}^2$ to $10^{-15}$ on the cubic, the four-port and the K1 net, with any hop. The neighbors' whole mismatch is the weight. The swing then has to be tiny itself, 9.1e-17 of a beat, and plus and minus are almost alike.

If the coupling makes that swing by itself, in all directions of space, it has to sit within 7e-32 of its threshold (cubic net, 1.0981 hops). That is worse than the number it should explain.

**A lead, by a closed formula only:** for waves that run along lines there is no threshold. There a coupling of 4 per cent of a hop makes a swing of 9.1e-17 of a beat, and one per cent more coupling only makes it 1.5 times as large. So a tiny number comes for nothing where waves have one direction to run in. Nature's electron runs in all three with one speed, so the lines could at most be the place where the tie is made. A force that grows slowly toward long distance does the same in all three directions. That is how color makes the proton light.

## 7. Geared or locked? (Q1676, Q1677 hold)

- In some magnets a count holds the total at exactly zero although the two sets are unlike: one sort of wave has a gap, so its number per repeat is whole, so the difference is whole, so it is zero. That is as close to "geared" as real materials come.
- For the electron it is the wrong sum. With the sum of all signs locked at zero and unlike sets, the weight is left as the cube of the swing (Q1643).
- What the electron reads is locked only by a mirror. With two windings that is just what is needed, and all four orders have it. The small number then sits in the grip between the windings.

## 8. Energy

- **In:** each voxel that finds its opposite neighbors gives off the preference, one to two beats at one depth.
- **Stored:** the filled waves take back 0.1 to 2 beats of it, because they would lie lower with one sign everywhere.
- **Out:** the rest leaves as waves or heat when the pattern forms. Where to is not known. Nothing flows once it stands.
- **What pays for the gap:** nothing in this step. The preference is an input.

## 9. What this does not say

Not whether voxels have such a preference. Not that the exchange of hops acts on the sign of a tie. Loose foams: neighbors' preference there leaves a third to a half of the windows unhappy, and no mirror (un-audited, foam-seam lane). Top speed and purity stay as in the note before.

## The ten lines

| Line | Result |
|---|---|
| Q1668 | holds: proof, 200 of 200 |
| Q1669 | **fails:** no one-over-thickness law. K2 0.47 to 0.56 (inside), G 0.65 to 0.88 (outside) by the letter |
| Q1670 | **fails in its numbers:** 110 to 690 times too weak, not 100 to 300; hops hold up to 0.5 to 1.9 depths, not 0.7 to 1.5. Under a tenth of a depth for charges holds |
| Q1671 | **fails in one clause:** hematite's lean survives the exchange on D and G. The rest holds |
| Q1672 | holds, by argument and with the purity numbers |
| Q1673 | holds: 1e-15 on three nets |
| Q1674 | holds: 7e-32 |
| Q1675 | holds: 321 dB, 4e-19 to 1.3e-18 m, 165 to 180 dB |
| Q1676 | holds: published for magnets, the cube from Q1643 |
| Q1677 | holds, as a reading |

## Sources

- Weak ferromagnetism in hematite: arXiv 2301.13094 (measured lean 0.0554 degrees; "The isotropic couplings are about a hundred times larger than the magnitudes of the dm vectors"), arXiv 1008.3092 (lean proportional to $|D|$).
- Compensated magnets locked by a count: arXiv 2502.18136 ("it will then be exactly zero due to the constraint of Luttinger's theorem").
- Net electrons whose weight changes sign under a shift by one site: arXiv 2501.10862.
- Ordering temperature 0.31 hops at a price of 6 hops on the cubic net: cond-mat/0007042.
