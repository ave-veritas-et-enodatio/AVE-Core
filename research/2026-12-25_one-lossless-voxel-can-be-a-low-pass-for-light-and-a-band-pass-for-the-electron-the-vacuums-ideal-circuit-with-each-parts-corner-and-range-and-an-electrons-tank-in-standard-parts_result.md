# One lossless voxel can be a low-pass for light and a band-pass for the electron: the vacuum's ideal circuit, each part with its corner and its range, and an electron's tank in standard parts. The electron's tie shifts its top speed in the first power of the spacing, and nothing pays for the line's own noise

**Date:** 2026-12-25, 18:57Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level, *mine* and un-audited. Paper only: waves of fixed nets, one wave number or one beat at a time, chains of fixed parts, integrals and arithmetic. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-25_one-voxel-two-filters-low-pass-for-light-and-band-pass-for-the-electron-and-the-range-in-which-each-part-of-the-vacuums-ideal-circuit-holds-definitions-and-tests_prereg.md`
Prereg-commits: `e6f386f` (thirteen lines, Q1900 to Q1912) and `29d39e8` (four lines on the electron's tank, Q1913 to Q1916, with light's filter already worked by then).

**Tags.** *Kind:* what one voxel does to light's wave and to an electron's, and the parts a circuit of the vacuum needs. *Where:* one voxel, and stretches of the net. *How fast:* from rest to the voxel's own beat. *How strong:* small signal; the pair clamp and the bend (Q1910) are large signal. *Depends on our net:* Q1900 to Q1902, Q1905 to Q1908 and Q1912 have numbers for four ports. The rest holds on any net.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which ties a weight to a beat, an own length, and a flux to a turn.** Light's speed and 377 ohms. The electron's weight and charge. The spacing, $3.5\times10^{-29}$ m, the most that light allows on four ports, so every frequency of a voxel below is a lower limit. *Corrected 20:12Z:* the electron of this box asks for less than $7\times10^{-32}$ m (section 12). Measured limits as in section 9 of the test note.
**Put in by hand:** four open ports; one top speed for light and the electron (allowed by *Grant*); how far apart the electron's two resonances sit, which is its weight.
**Working assumption** (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one. Q1904 and Q1909 need it.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Identity*, *arithmetic*: could hardly have failed. *Added after*: not among the fixed lines.
**A change of letter.** The first scripts named section 9XA of the living document. Another step took that letter at 18:45Z. This step is section **9YA**, row and question 240.

*Grant*, 2026-12-25, 17:49Z: "How can we apply standard rules to this that we've used to make simplifications and ideal circuits? For example. if the voxels are braced on either side by a massive absolute pressure but tiny differential, then the bounds on either sounds would be stiff as heck, but things biased close to that level would behave only within the relative regime right?" Then: "-3db cutoff, ect. what tools do we have?" The coordinator offered one ideal circuit on a page, starting with one voxel worked as two filters, and *Grant* said "yes start that" at 17:53Z. At 18:16Z: "ok, can we draw an equivalent circuit with these standard components (but things like 0 ESR) to model an electron tank?"

## 1. In short

- **Yes, one lossless box does both.** On one set of four contacts it passes two waves of light from nought, exactly one electron from its rest beat up, and nothing else below half the voxel's own beat, $6.8\times10^{35}$ Hz. No part burns anything, and all voxels are alike.
- **The two filters are one kind of ladder.** A ladder has two resonances, one in the line and one to ground. Light's two sit together at nought: a contact passes no steady current, and a ring holds no steady voltage. The electron's two sit $2.47\times10^{20}$ Hz apart, and between them nothing runs. That gap is its weight.
- **Light's filter** is the textbook ladder of coils and capacitors. One section is a three-pole Butterworth, −3.01 dB at its hard edge, which lies at 2.04 to $2.36\times10^{36}$ Hz. The voxel shows first as a delay and never as a loss.
- **The electron's filter** takes $1.1\times10^{16}$ voxels in a row to be a filter at all, because each voxel ties its two halves by only −321 dB. One electron length, $3.86\times10^{-13}$ m, is −3.01 dB at the edge.
- **A price that I had not foreseen.** The tie shifts the electron's own top speed in the *first* power of the spacing over its length, 3.0 parts in $10^{17}$, and the shift can not be nought in this box. Measured is a match to 2.5 parts in $10^{20}$ (electron faster) or 4 in $10^{19}$ (light faster). So either somebody trims the two to that, or voxels are closer than $2.9\times10^{-32}$ or $4.6\times10^{-31}$ m, by the sign of the shift. ***Corrected 20:12Z, section 12:* a trim does not do it.** Short waves of the two drift apart as well. Voxels have to be under $7\times10^{-32}$ m with the best trim, and under 2.4 or $3.8\times10^{-32}$ m with none.
- **An electron's tank in standard parts:** three circuits, and what each has and lacks, in section 5. The best is two one-way lines with a gyrator between them. None gives a whole charge.
- **Small signal around a stiff bias holds,** as *Grant* has it. In a steady field as strong as the strongest laser light so far the line's capacitance is up by 1.3 parts in $10^{10}$. At the pair clamp itself it is up by 1.7 parts in 10,000.
- **By the rule fixed beforehand** lane C stands if Q1903, Q1905 and Q1907 hold. Q1903 and Q1907 do. Q1905 holds for what matters, one electron and no more, and fails in its 10 per cent for three of the five values tried of one constant of the voxel. So the lane stands for two of them, $b=\pm1$, and more loosely for the others.
- **Of the seventeen lines fourteen hold in full. Three fail in one clause each:** Q1905, Q1906 and Q1908.
- **Nearly all of this is known.** The filters are textbook, the two one-way lines are the electron's equation in one dimension, and the loads, the clamp and the bend are in print. New for this branch are the one box with its counts, the shift in the first power, and the parts with their ranges side by side. **It is no support for voxels.** The circuit is built so that long waves are the known ones.

**Words** are those of the test note's section 2. *Beat* is frequency, *floor* the lowest beat at which a wave runs, *hard edge* the beat past which none does, *tie* the part between an electron's two halves, *lean* how unevenly a moving wave sits on the two.

![An electron's tank in standard ideal parts: one line with coils to ground, and two one-way lines with gyrators between them](2026-12-23_spherical-voxel-working-scripts/circuit/out/electron-tank.svg)

## 2. Energy in, energy stored, energy out

| Case | In | Stored | Out | What pays |
|---|---|---|---|---|
| (a) Light in its band | what is sent in | power times delay, $1.35\times10^{-37}$ s for one section | what passes and what comes back | no gap, to 3 parts in $10^{11}$ |
| (b) Light above its hard edge | what is sent in | 0.93 of what one section holds at rest, at 1.3 times the edge, however long the stretch | all comes back | no gap |
| (c) An electron at rest | 511 keV when it is made, and as much for its positron | 511 keV. On two one-way lines half on each, nothing in the tie. On one line half in the coils to ground and half in the capacitors | nothing | no gap. It rings with no loss, a Q of at least $1.6\times10^{57}$ from its measured lifetime |
| (d) An electron below its edge | what is sent in | nine tenths of what is held sits within 1.15 fade lengths | all comes back from a thick wall | no gap |
| (e) A pair at the clamp | 1.022 MeV out of the field | 1.022 MeV in the pair | 1.022 MeV when they meet again | whatever drives the field |
| (f) The bend of the capacitor at the clamp | 1.7 parts in 10,000 more for a small extra field | in the loads | the same, when the field goes down | the field's own source |
| (g) **The line's own noise** | nothing | $4.17\times10^{21}$ eV, 667 J, for each voxel | nothing | **Nothing here pays for it.** As $1.0\times10^{88}$ J/m³ it is $1.9\times10^{97}$ times the measured level |

## 3. The fixed lines and what became of them

**Light's filter**

- Frozen (Q1900): "on the four-port net light's two waves have one and the same beat at every wave number, to 1e-9 of it, and it is omega^2 = (3/4)(c/d)^2 (3 - cos 2a cos 2b - cos 2b cos 2c - cos 2c cos 2a), with a, b, c the wave number along the three cube axes times d/sqrt3; the band ends at sqrt3 c/d, which is 2.36e36 Hz for voxels 3.5e-29 m apart" **Holds** (*identity*). 20,000 wave numbers at random. The two beats differ by 5e-15, the formula is met to 2e-14, and the largest beat is $\sqrt3$ to 2 parts in $10^7$ on the grid: $2.361\times10^{36}$ Hz.
- Frozen (Q1901): "along a cube axis and along a contact the net is the textbook ladder of coils and capacitors, one section every 2d/sqrt3 and every 4d/3, with its hard edge at sqrt3 and at 3/2 c/d; in no direction does the hard edge lie lower than 3/2 c/d" **Holds.** The ladders are met to 7e-16. In 20,003 directions the hard edge lies between 1.500 (along a contact) and 1.732, with a mean of 1.66.
- Frozen (Q1902): "a stretch of that net between two smooth lines of 377 ohms has its -3 dB point between 0.910 and 1.000 of the hard edge, whatever its number of sections; one section is the three-pole Butterworth filter with -3.01 dB exactly at the hard edge; what does not come through comes back, so nothing is lost at any beat" **Holds.** Slabs cut from the net itself, 1 to 8 sections along both lines, meet the formula to 2.5e-10 and lose less than 2e-15. The −3 dB point is at 1.000 of the edge for one section, 0.911 for two, 0.934 for three, 0.967 for five, 0.917 for ten and 0.910 for a thousand. One section is 18.0 dB further down one octave on.

**What could give light a floor**

- Frozen (Q1903): "two parts give light a floor: a coil from each contact to a common ground, at 1/sqrt(Lg C0), and a capacitor in series in each ring, at 1/sqrt(L0 Cr); with both in, (w^2 - wg^2)(w^2 - wr^2) = w^2 wk^2 at every wave number, wk being the plain net's beat; each also sets ringing, at the floor's own beat, two patterns that had stood still; in 200 random draws of other hidden parts, contact open and ring a short at rest, the floor stays at nought" **Holds.** To 6e-15. In all 200 draws of other hidden parts the beat over the wave number stays at 1 to 2 parts in a million.
- Frozen (Q1904): "the electron's filled levels load light's line and make no such coil: under an even flux on all contacts the two parts of their answer cancel, to 1e-7 of either, for weights of 0.3 to 1 hop of either sign" **Holds** (*identity*). The two parts cancel to 5e-9 or better, for weights of ±0.3 to ±1 hop.

**The electron's filter**

- Frozen (Q1905): "the same four ports pass exactly one electron: over the whole zone every solution under 0.5 c/d lies on w^2 = w0^2 + c^2 k^2 to 10 per cent, its lower edge is w0 to rounding, and with b = 1 or -1 the miss goes as the square of kd with a factor under 0.2" **Holds but for one clause.** 7,500 wave numbers for five values of $b$ and two weights: two levels up and two down for one electron, and nothing else under 5.9 $c/d$. The lower edge is $\omega_0$ to 1e-13. For $b=\pm1$ the law is met to 2.6 to 5.8 per cent up to 0.5 $c/d$, and the miss is 0.066 to 0.135 times $(kd)^2$. **For $b=2$, 0.5 and −0.4 it is off by 14 to 21 per cent there,** because the miss then goes as the first power of $kd$.
- Frozen (Q1906): "under the edge its wave fades alike in all directions, 8.69 dB for each electron's length in the middle and sqrt(1 - (w/w0)^2) times that elsewhere; the net's miss goes as the square of d over the electron's length; 4 to 5 eV under the edge it is 8.9 to 10 dB an angstrom, as tunneling microscopes measure" **Holds but for its second clause.** The fade is alike in all directions as the spacing goes to nought, 8.69 dB for each electron length in the middle. Over copper it is 8.90, 9.44 and 9.95 dB an ångström at 4, 4.5 and 5 eV, against 8.7 to 10.4 measured. **But the net's miss goes as the first power of the spacing over the electron's length,** $\pm d/3\bar\lambda$ for $b=\pm1$, that is $3.0\times10^{-17}$. Only the spread between directions goes as the square. Section 6 says what follows.

**One box for both, and its energy**

- Frozen (Q1907): "one lossless box with four ports does both at once on one set of contacts: on contacts that pass a signal in d/3c it gives, for long waves, two waves of light from nought and one electron from w0, both with top speed c, and nothing else under 0.5 c/d; the electron's lane then needs no store inside the voxel, and light's needs a third of its own there, d/12c in each of its two patterns; the two patterns that light leaves over have to be turned into each other, which takes a gyrator" **Holds.** 1,400 wave numbers. Light: two waves, at $c$ but for $-0.004$ to $-0.013$ times $(kd)^2$. Electron, with a rest beat of 0.05 $c/d$: one, but for $-0.056$ to $+0.019$ times $(kd)^2$. Nothing else under 0.5 $c/d$. Without its own store light would run at 1.5 $c$. With its two left-over patterns kept or turned over in place of turned into each other there is a third wave, and speeds from 0.03 to 1.58 $c$.
- Frozen (Q1908): "in both lanes the energy that sits in a stretch is the power that comes in times the delay, to 1 part in a million, in the band and out of it; light's is half on the contacts and half in the rings at every beat; the electron's is split (1 + w0/w)/2 and (1 - w0/w)/2 between its two tanks, so at rest one tank holds all of it, and its speed over c is twice the root of the product of the two shares; under the edge all power comes back, and nine tenths of the energy held sits within 1.15 fade lengths" **Holds but for one clause.** Energy is power times delay to 2.8e-11 for light, 1 to 10 sections, from 0.05 to 1.3 of the edge, and to 4.5e-12 for the electron, in the band and out of it. The electron's shares are met as the voxels get small, with a miss of the first power. At rest one tank holds all. Nine tenths sit within 1.150 fade lengths. **Light's energy is half and half in a wave that runs, to 2e-15, but not in a short stretch that sends some back:** there the contacts hold 0.48 to 0.71 of it.

**The parts that follow from these**

- Frozen (Q1909): "the corner of a load is no beat: it goes by w^2 - c^2 k^2, so a lone wave of light never meets it at any beat; for near fields the electron's load reaches half of its final slope between 2 and 2.6 electron weights, 0.38 to 0.5 of the electron's length; all known loads together shift light's line by 1 per cent at 0.25 to 0.4 GeV" **Holds.** 2.289 electron weights, 0.437 of its length. The 1 per cent comes at 0.298 GeV with a fit to data for the quarks and at 0.296 with a lattice calculation. Of it the electron gives 0.86, the muon 0.07 and the quarks 0.07.
- Frozen (Q1910): "the pair clamp has one curve for level and rate: with g = w m c/(e E) the exponent pi E_S/E is 5 to 15 per cent smaller at g = 1 and half as large at a g between 5 and 5.5; in one cubic micrometer over 10 femtoseconds the first pair comes at 6 to 7 per cent of E_S; and at E_S itself the line's capacitance, for a small extra field, is up by less than 1 part in 1000" **Holds.** The exponent is 9.4 per cent smaller at $g=1$ and half as large at $g=5.30$. The first pair comes at 6.31 per cent, $8.3\times10^{16}$ V/m, and there 1 per cent more field gives 1.7 times the pairs. The capacitance is up by $1.68\times10^{-4}$ at $E_S$, where the law for weak fields would have $3.1\times10^{-4}$, and it turns down again past that.
- Frozen (Q1911): "what a voxel does to light shows first as a delay and never as a loss: timing of the burst GRB 221009A allows voxels 7 to 9e-28 m apart, 20 to 25 times what the electron's wave allows, and at 3.5e-29 m the highest light seen, 2.5 PeV, is at 2.5 to 3.1 ten-millionths of the hard edge" **Holds.** 7.0 to $8.1\times10^{-28}$ m, 20.0 to 23.1 times. The highest light seen is at 2.5 to 2.9 ten-millionths.
- Frozen (Q1912): "light's noise on the four-port net is 4.1 to 4.2e21 eV for each voxel at 3.5e-29 m, half a quantum for each wave and one wave for each voxel, and nothing in this circuit pays for it" **Holds.** $4.166\times10^{21}$ eV.

**The electron's tank in standard parts**

- Frozen (Q1913): "one line with a coil to ground, and two one-way lines with a coil between them, are one and the same circuit, and both give w^2 = w0^2 + c^2 k^2; a capacitor in the coil's place gives no floor in either, it only slows the line" **Holds.** The two circuits are the same to 1e-16. With a capacitor for the tie the floor is nought.
- Frozen (Q1914): "the lean tells the ties apart: with a coil a wave of speed v has (1 + v/c)^2/4 and (1 - v/c)^2/4 of its energy on the two lines and the rest in the coil, with a gyrator (1 + v/c)/2 and (1 - v/c)/2 and nothing in the tie; the electrons of beta decay show a polarization of v/c, measured to a few per cent, which fits the gyrator, and the coil would give twice that for slow ones" **Holds.** The coil makes the lean $2\beta/(1+\beta^2)$, with $\beta=v/c$, and the gyrator $\beta$. Tritium's electrons show $1.005\pm0.026$ times $\beta$, all with $\beta$ under 0.26 (*published,* Koks and van Klinken 1976, as quoted by Severijns, Beck and Naviliat-Cuncic, who warn that polarimetry at such low energy may have a larger error than stated). For those the coil would give 1.9 to 2.
- Frozen (Q1915): "on a carrier any lossless tie will do: a capacitor or a coil between the lines, or one line with a tank in series and a tank to ground tuned 2 w0 apart, gives the electron's law and the gyrator's lean, with a miss of the order of w0 over the carrier" **Holds.** On a carrier a hundred times faster than $\omega_0$ a capacitor between the lines misses half the split by 2.9 per cent and a coil by 1.0. On one a thousand times faster it is 0.3 and 0.1. The middle moves by a bit under or over one part in the ratio.
- Frozen (Q1916): "a tank at 377 ohms that holds one electron's energy sloshes 4.7 electron charges, and one at h/2e^2 = 12,906 ohms 0.8; for each voxel at 3.5e-29 m the coil to ground is 0.18 henry beside a line coil of 1.5e-33 henry, and the two-line tie passes -321 dB a voxel" **Holds** (*arithmetic*). 4.67 and 0.80 charges, 0.183 H beside $1.51\times10^{-33}$ H, −320.9 dB.

## 4. The circuit, part by part

"Good to 1%" is the range in which the part's plain law is off by less than 1 per cent. Marks: **P** put in, **F** follows from those, **L** taken from another step as it stands there.

| Part | Value | Corner | Good to 1% | Met by a measurement? | |
|---|---|---|---|---|---|
| Contact capacitor and ring coil | $7.16\times10^{-40}$ F and $1.02\times10^{-34}$ H, 377 ohms | 2.04 to $2.36\times10^{36}$ Hz | a pulse up to $2.9\times10^{35}$ Hz, the impedance as well | corner no. Light is seen to $9.0\times10^{29}$ Hz (*corrected,* it said $6.0\times10^{29}$), and the timing of a burst allows voxels up to $7.0\times10^{-28}$ m apart | P |
| Coil from light's line to ground | none. If there is one, over $6\times10^{44}$ H on a contact. A capacitor in each ring: over $4\times10^{39}$ F | under $2.4\times10^{-4}$ Hz | | no floor seen down to there | charge is kept, flux lines do not end |
| Electron's tie | −321 dB a voxel. As a coil to ground on a line of 12,906 ohms 0.18 H a voxel | $1.236\times10^{20}$ Hz | 3.7 to $5.8\times10^{35}$ Hz, by the box | yes: rest energy, tunneling | P, it is the weight |
| Loads on light's line | 1/137 for each charge squared | no beat, a length: 0.44 of the electron's | outside $6.6\times10^{-16}$ m, 0.30 GeV | yes, the coupling grows at short range | 1/137 P, the rest F |
| Pair clamp | $1.32\times10^{18}$ V/m, and sooner at beats above $1.24\times10^{20}$ Hz times field over clamp | first pair in 1 µm³ and 10 fs at $8.3\times10^{16}$ V/m | 1 per cent more field, 1.7 times the pairs | not by a field alone. The strongest laser light is 1,500 times under it | F |
| Bend of the capacitor | $3.1\times10^{-4}$ times (field over clamp)² | none before the clamp | as a fixed capacitor up to the clamp, and along a steady magnet to $7.0\times10^{10}$ T | light is seen to scatter off light. The slowing itself is not seen yet | F |
| The line's own noise | $\frac12hf$ a wave | 62 GHz, where it equals the sky's 2.7 K, −194 dBm/Hz together | | yes, Lamb shift and Casimir force | Planck's constant, P |
| Bias rail | 174 GeV | its ripple, 125.2 GeV, $3.03\times10^{25}$ Hz | as a steady rail to a tenth of that | yes. Ties: electron $2.9\times10^{-6}$, W 0.46, Z 0.52, top quark 0.99, light none | P |
| Sag | L and C up together, $7.0\times10^{-10}$ at the ground | none seen | small sags | yes, at rest | L, section 9WA |
| Voxel's own ceiling | its coil at 27 electron charges a hop, its capacitor at 59 to 86 charges on one voxel | $1.5\times10^{21}$ A a port | to a seventh of that (*arithmetic*) | no | L, sections 9TB and 9TC, at $8.9\times10^{-31}$ m |
| Steady level | $5.25\times10^{-10}$ J/m³ | | sags by 0.3 to 0.8 per cent since redshift 2, or not at all | the level yes | L, section 9UA |
| A part that passes charge only in whole units | | | | whole charge is | **missing** |

**What each standard rule gave**

| Rule | Here |
|---|---|
| Small signal around a stiff bias | holds all the way to the clamp |
| Cutoff and −3 dB | light from above, the electron from below, sixteen powers of ten apart |
| Impedance and matching | light's line 377 ohms, the electron's own wave 12,906. To an electron a voxel is a mismatch of −321 dB |
| Scattering table of a four-port | the one box of section 6 |
| Stored energy is power times delay | holds for both |
| Common mode and differential | the electron's two patterns: all four ports in step, and the half pattern |
| Clamp | one curve for level and rate |

## 5. An electron's tank in standard parts

Each for one electron length of line, with no resistance anywhere.

1. **One line.** Series coil $4.85\times10^{-19}$ H, capacitor to ground $3.42\times10^{-24}$ F, and beside it a coil to ground of $4.85\times10^{-19}$ H, at 377 ohms. The capacitor to ground alone, a Y cap, is light's own part. The coil beside it is what makes it ring at $1.24\times10^{20}$ Hz.
2. **Two one-way lines,** one running right and one left, tied by one gyrator of the line's own ohms. The tie stores nothing.
3. **Shop parts on a carrier.** A coil and a capacitor in the line, tuned to $f-f_0$, and a coil beside a capacitor to ground, tuned to $f+f_0$, with $f$ any much higher carrier.

| Behavior | 1. One line | 2. Two lines | 3. On a carrier |
|---|---|---|---|
| Rest beat | yes | yes | yes, counted from the carrier |
| Inertia | yes | yes | yes |
| Lean when it moves | up to twice what is measured | $v/c$, as measured | $v/c$ |
| A capacitor as the tie | only slows the line | only slows the line | as good as a coil |
| Sign of the charge | takes a second copy, a quarter turn behind | the same | electron above the carrier, positron below |
| Spin | none | a label: one pair of lines for each way it can point | the same |
| Whole charge | none | none | none |

## 6. The box, and the shift that I had not foreseen

**The box.** A contact is a pair of one-way lines, matched, that a signal crosses in $d/3c$. That is three times as fast as the wave that gets on through the net. Light's lane has one number a port: its four ports in step are open at rest, two patterns have a store of $d/12c$ each, and the two that are left over are turned into each other by a gyrator. The electron's lane has two numbers a port: a tank across the line for the four ports in step, a tank in the line for the half pattern, and a constant answer $b$ for the third pattern. All tables are lossless to rounding.

**The shift.** In this box the wave under its edge fades as if the electron's top speed were off by $\left[(b+1/b)\,\omega_0+(b-1/b)\,E\right]d/6c$, with $E$ the beat counted from the middle (*mine,* met by the numbers to the second power). No real $b$ makes $b+1/b$ nought, and its least size is 2. So the least shift is $\omega_0d/3c=3.0\times10^{-17}$ at $3.5\times10^{-29}$ m.

- **Measured** is that the two top speeds agree to $2.5\times10^{-20}$ if the electron is the faster ($b=-1$) and to $4\times10^{-19}$ if light is ($b=+1$). *Corrected:* the second is $3.7\times10^{-20}$ since light of 3.7 PeV has been seen (section 12).
- **So with a tie of this kind** somebody has to trim the electron's store against light's to that, 75 to 1,200 times finer than the tie itself disturbs it. Or voxels are closer than $2.9\times10^{-32}$ m, or $4.6\times10^{-31}$ m (*by head*). ***Corrected:* this is wrong as an either and or.** The trim is not enough, and the second figure is ten times too large (section 12). At Planck's length the shift is $1.4\times10^{-23}$ and nobody would see it.
- It adds to section 9SA, where equal top speeds are a number set by hand. There the two sides had no reason to be equal. Here even a match made without the electron's weight is spoiled by the weight.
- **It picks the constant $b$** (*added after, by head*). For $b$ other than $\pm1$ the second term grows with the beat, and the limits above come from light and electrons of about a PeV, where $Ed/c$ is $2\times10^{-7}$. So $b$ is $\pm1$ to about a part in $10^{12}$. The boxes in which Q1905 fails are ruled out by that.
- **A lead, not followed up:** whether a box with more patterns, or a tie spread over a voxel and its neighbors, has no first power at all.

## 7. Checked a second way

- **Light's filter** in the project's network analyzer and in scikit-rf: 1, 2, 5 and 10 sections, to 4e-14.
- **The electron's band-pass** in the same analyzer, as a line with a cutoff: to 2e-15. And in waves sent through 86, 174 and 346 layers of the box itself, one electron length each: to 0.0042, 0.0021 and 0.0011 of the power, so it closes in as the first power.
- **The box's count of waves** from the angles of its table over the whole range in place of a search for each beat: 828 for light and 1,720 for the electron, the same.
- **The clamp's curve** by elliptic integrals, **the loads' slope** by its closed form, **the bend** by a turned path of integration: the same.
- **An outside check** was not made. Nobody else has looked at this step.

## 8. What went wrong on the way

- The formula for a slab read nought times infinity at the hard edge. Rewritten with its limit; no number moved.
- The tie on a carrier was half as large as it should be in the first run. Found before anything was stored.
- At wave number nought the electron's problem was badly posed for the solver. It is now solved for one over the beat.
- For the ladder's delay I had one sign the wrong way round, and one of my own checks on the lattice fit was tighter than the fit.
- **What I had said wrongly** beforehand: that the electron's miss goes as the square for every quantity (Q1906), that its law holds to 10 per cent whatever $b$ (Q1905), and that light's energy is split evenly at every beat even in a short stretch (Q1908).

## 9. What it does not show

- **That there are voxels.** Every long wave is the known one by construction.
- Why an electron has two halves, or why its two resonances sit where they do. Section 9XA has found that a line's end does not bring them.
- A whole charge, exclusion, or spin as more than a label. Why 1/137.
- That the box is the only one. The upper edge of the electron's band depends on it: 1.6 to 2.9 $c/d$ with the store in the contacts, 2.5 to 6.0 with tanks in the voxel.
- What pays for the line's own noise.
- How the parts act on each other when several are driven hard at once.

## 10. Sources

- Floor of light: Particle Data Group 2026, $10^{-18}$ eV; fast radio bursts, arXiv:2511.14163. Timing of GRB 221009A: LHAASO, arXiv:2402.06009. Highest light: LHAASO, arXiv:2310.10100, 2.48 PeV; *since corrected* to $3.735\pm0.411$ PeV from Cygnus X-3, LHAASO, arXiv:2512.16638, and arXiv:2611.14028. The Crab nebula's electrons of 2.3 PeV: C. Li, B.-Q. Ma, arXiv:2204.02956. Electron's lifetime: Borexino, arXiv:1509.01223.
- Beta decay's lean: N. Severijns, M. Beck, O. Naviliat-Cuncic, arXiv:nucl-ex/0605029, page 32 of the preprint.
- Tunneling over copper: Phys. Rev. B 92, 235443. Strongest light: about $10^{23}$ W/cm² (2021; Nature 652, 1153, 2026).
- Loads from quarks: the fit of Burkhardt and Pietrzyk as printed in arXiv:2209.03234, table I; lattice, arXiv:2511.01623.
- *Standard:* Uehling 1935; Heisenberg and Euler 1936; Schwinger 1951; Brezin and Itzykson 1970; Butterworth 1930; Tellegen 1948.

## 11. Scripts

In `research/2026-12-23_spherical-voxel-working-scripts/circuit/`: `ci_lib.py` and `ci_tables.py` (shared parts and the box's tables), `ci_light.py` (Q1900 to Q1903, Q1912), `ci_tank.py` (Q1913 to Q1916), `ci_electron.py` (Q1904 to Q1906), `ci_box.py` (Q1907, Q1908), `ci_pace.py` (*added after,* section 12), `ci_rest.py` (Q1909 to Q1911 and the parts), `ci_check.py` (second ways, and the curves of the page), `ci_draw.py` (drawings), `ci_page.py` with `ci_page.src.html` (the page *The vacuum's ideal circuit*, which checks its typed numbers against the stored ones). Stored numbers in `out/`.

## 12. Corrected since (20:12Z)

A remark from the lane of section 9UB made me look again. It said that my $4\times10^{-19}$ was out of date. That is right, and there is a larger fault beside it. Script: `circuit/ci_pace.py`, numbers in out/pace.json. *Mine,* un-audited.

- **The highest light seen** is $3.735\pm0.411$ PeV, that is $9.0\times10^{29}$ Hz, and not 2.48 PeV. In Q1911 that puts it at 3.8 to 4.4 ten-millionths of the hard edge in place of 2.5 to 2.9. Light may then outrun electrons by $3.7\times10^{-20}$ at most, or $4.7\times10^{-20}$ with the lower end of the error, or it would fall apart into pairs on its way. By the shift of long waves alone that means voxels under 4.3 to $5.5\times10^{-32}$ m, and not $4.6\times10^{-31}$.
- **I had looked at long waves only.** The square of $kd$ matters more. In this box a short electron wave runs at $1+a(kd)^2$ of its top speed with $a=-5/54+S/9$, and light with $a=1/1296-S/72$, where $S=n_x^4+n_y^4+n_z^4$ goes by direction, from 1/3 along a contact to 1 along a cube axis (*fits,* to 7e-9). So an electron gains along an axis, where light loses, and it loses more than light along a contact.
- **At $3.5\times10^{-29}$ m the box fails.** An electron of 2.3 PeV would outrun light along an axis by $9.2\times10^{-15}$, 370,000 times what is allowed. Electrons above 60 to 145 TeV would shed light, and light above 120 to 225 TeV would fall apart into pairs. Both are seen at far higher energies, up to 2.3 and 3.7 PeV.
- **A trim does not mend it,** since it moves all waves alike, and the drift has one sign along an axis and the other along a contact.

| Largest spacing the box allows, if the particles meet every direction of the net | |
|---|---|
| nothing set, $b=+1$ | $3.8\times10^{-32}$ m |
| nothing set, $b=-1$ | $2.4\times10^{-32}$ m |
| the best trim | $7.1\times10^{-32}$ m ($8.1\times10^{-32}$ with light of 3.3 PeV) |

- **The kindest reading** takes one line of sight alone, to the Crab nebula, and a trim made for it. Half of all directions then still ask for less than $2.4\times10^{-30}$ m. Nine in ten ask for less than $6\times10^{-30}$.
- **What it changes above.** Every figure for one voxel is quoted at $3.5\times10^{-29}$ m. At $7\times10^{-32}$ m a voxel's own frequencies are 500 times higher, its coil, its capacitor and its delay 500 times smaller, its noise 500 times larger, and the tie is −375 dB a voxel in place of −321. The verdicts on the fixed lines stand as they are. So do both filters, the tank, the clamp and all that is far slower than a voxel.
- **Energy.** An electron that outruns light would pay for the light it sheds out of its own motion, until it is down to some 60 to 145 TeV. *In* nothing, *stored* its motion, *out* that light: no gap, and it is not what is seen.
- **It is nothing new for this branch.** Section 9AG had met the same drift on four ports, and section 9UB has it for voxels in good order and without order. I should have carried it over. Question 211 asks which spacing to quote from now on.
