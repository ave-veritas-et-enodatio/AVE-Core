# Can one mix of plus and minus voxels hold the electron's two halves? Purity, top speed against light, and the weak label. Definitions and tests

**Date:** 2026-12-25, 21:15Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` · **Lane class:** test note, lines fixed before any script of this step. Paper only.
**Whose question.** The coordinator's, after the audit thread found that a strong mix blends the true left and right halves. *Grant,* 2026-12-25, 20:55Z, on the motor view with speed as an ideal transformer between the halves: "I like this framing a lot, feels more natural. Apply this to any existing contentions we have".
**Known before the lines were fixed.** From the sponge step (commit `ef7c69c`): top speeds and true shares at 1, 3, 6 and 12 depths. From the coordinator: purity 0.84 gives 10.6 dB; the slow-down goes as (2 + purity)/3; a stronger bare hop could trim the speed; "swing under 0.19 beat".

## Words

- **Mix:** the balanced pattern of plus and minus voxels (earlier: sponge). Four orders: D (four-port net), K1 and K2 (Kelvin's foam, 8 or 10 unlike neighbors), G (three-port net and its mirror).
- **Depths:** strength of the mix in beats, $M_0 s/\hbar v$.
- **True halves:** what the wave equation calls left and right before the mix is there. **New halves:** the two that stay weightless in the mix.
- **Purity** $g$: true own share minus true other share of a new half. **Front-to-back ratio in true halves:** $(1+g)/(1-g)$, in dB as a power ratio.
- **$u$:** new top speed over the one without the mix. **Label:** what the W grips.

## The lines

- (Q1656): "the new top speed is an account of four shares of a new half: $u=S-V/3+V'/3-S'$ (own half straight, own half turned, other half turned, other half straight). It holds in all four mixes to 1e-6 from 0.25 to 12 depths. So $u$ never exceeds $(2+g)/3$, for any pattern at rest, and 200 random patterns do not break it"
- (Q1657): "in true halves there is a ceiling: 19 to 24 dB at half a depth, 12 to 18 dB at 1 depth, 4 to 7 dB at 3, 1 to 3 dB at 6, under 1 dB at 12; it does not climb with the electron's energy (the same to 2 per cent up to a tenth of a radian a voxel)"
- (Q1658): "if the weak label sat on the true left half, the right half would feel the W with $r=(1-g)/(1+g)$ of the left's grip. Muon decay ($r$ under 0.023) leaves at most 0.6 to 1 depth, the Z's axial pull ($r$ under about 0.002) at most 0.2 to 0.3"
- (Q1659): "in new halves there is no ceiling: in K1 and K2 the new hand is exact at every wavelength, because a shift by one voxel together with a turn of sign of one true half changes nothing; in D and G the two hands mix only from the third power of the wave number on, which leaves over 240 dB at 2.3 PeV"
- (Q1660): "but no label of whole numbers on voxels can sit on the new left half alone: followed through one repeat of the order, a wave of the one new hand comes back as the other. So one mix drives both halves or neither, and a single mix can not be the whole electron"
- (Q1661): "two mixes, one with the label and one without, do give an electron, one half from each. They leave two partners, and the same 174 GeV gives these the same weight as the electron if it joins both pairs of true halves, or a smaller one if it joins one pair. Never a larger one"
- (Q1662): "walls of their own do not help: two mixes with the same swap must cross, so the tie between a half on the one and a half on the other falls as a power of the depths and not as an exponential: from 6 to 12 depths by less than a factor of 4"
- (Q1663): "an offset a quarter turn out of phase with the rails goes through whole, at every strength and in every mix. What fades as the square is a difference in size between plus and minus. A phase between them that is not quite 180 degrees does not fade at all"
- (Q1664): "in a faint mix the electron is slowed by 0.018 to 0.035 times the square of the depths. Light on the same mix is slowed only through the electron's filled waves, by 4 to 9 per cent of that (1/137, 3.5e-29 m), at 1, 3 and 6 depths"
- (Q1665): "even if the unevenness is in the common highway itself, with the same local speed for light and electron and 377 ohms at every point, the two do not slow alike: the electron by the plain mean of 1/speed, light by less, with a gap of a third of the mean square of the variation. So a pattern at rest in the common speed may be at most a billionth deep"
- (Q1666): "their pull on each other through 1/137 closes 10 to 20 per cent of the gap between the voxel and the electron's weight, 35 to 60 with all known charges, and under 3 powers of ten if as many kinds of charge are at work as the 137 allows. 17 to 19 powers are needed"
- (Q1667): "a stronger bare hop trims the top speed. Then the next term is left, $E=uk(1+d(ks)^2)$ with $d$ negative and 0.0005 to 0.3 in size at 1 to 6 depths, which the Crab's light allows only for a spacing under some 1e-30 m; and the strength of the mix has to be the same everywhere to 1 part in 1e14 or better"

## What would count against the mix

If Q1658 and Q1660 hold, a single mix is out as the whole electron. If Q1661 holds, two mixes meet the partner problem that is open already. If Q1664 to Q1667 hold, the match of the two top speeds stays an input and becomes more delicate.
