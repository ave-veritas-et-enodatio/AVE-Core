# K5 answer: noise of light on neat rows and the waves of gravity

Units: energies per cube in hbar c/a, stiffness per volume in hbar c/a^4. Tags: [C] computed here, [D] derived on paper here, [R] read in print, [M] from memory, [H] by head only.
Nothing was stepped in time. Kept-back sums (a), (b), (c) were not touched. In particular I did not turn the limit round into "the width at which the weight would be allowed".

## 0. Short verdict
- The sums in the claim are right for ties between nearest neighbours: stiffness 0.712 hbar c/a^4, weight 1.4e20 eV at a = 3.7e-31 m, 42.9 powers of ten over the limit, 86 digits in the square. At 3.5e-29 m it is 38.9 powers and 78 digits, so "more than 40 / more than 80" is not true at that width.
- It is a BILL, not a no-go. A counter-term set by hand is allowed by everything the rows respect.
- "Whoever made gravity" and "neat rows that stand still" are both too broad. What costs is a pattern whose ties remember WHICH part is tied to which, at the scale a. I found a way out that keeps neat, unmoving rows: tie each part to all others by a smooth function of TRUE distance with a spread of about 4.5 widths (and a faint tail out to about 90). The free-wave bill then falls below 1e-86 without any number being tuned (6e).

## 1. Noise energy and stiffness
Shape: g_xx = e^h, g_yy = e^-h, g_zz = 1, so g^xx = e^-h, g^yy = e^h and the volume is kept exactly. X = 4 sin^2(kx/2) and so on, S = X+Y+Z, <> = average over the zone.
- E(h) per cube = 2 x 1/2 x <sqrt(e^-h X + e^h Y + Z)>. [D]
- First order in h: zero, because x and y swap.
- Second order: E = E0 + (1/2) K h^2, K = 2 <(X+Y)/(4 sqrt S) - (Y-X)^2/(8 S^1.5)>. [D]
- **E0 = 2.387602, K = 0.711721.** [C: zone grids 64/128/256 agree to 1e-7; an independent one-line integral over Bessel functions gives 2.387602 and 0.71172.]
- K = 0.795867 (from the links' own second order) minus 0.084146 (light's waves giving way).
- Larger stretches: E-E0 = 0.0890 (h=0.5), 0.3577 (1), 1.477 (2), 7.20 (4). Nearly a pure square, always positive.
- Checked for real light (link and face fields, both polarizations): same K, 0.71172. [C]
- Energies: at rest the cube holds 2.39 hbar c/a (2.0e5 J per cube at 3.7e-31 m; 4.0e96 J/m^3). A stretch h adds 0.356 h^2 hbar c/a^4. It is stored in light's noise, comes back when the stretch goes, and is paid by whatever stretches the shape, here the wave of gravity.

## 2. From stiffness to weight
Derivation [D]. Energy of a stretched shape U = (1/2)K h^2.
- Stress is minus twice the slope of the energy with the shape: T_xx = -K h, T_yy = +K h.
- Einstein, weak waves, crosswise part: (1/c^2) h'' - del^2 h = (16 pi G/c^4) T_xx = -(16 pi G K/c^4) h.
- So **w^2 = c^2 q^2 + w0^2, w0^2 = 16 pi G K/c^2, weight = hbar w0/c^2.**
- Check by the action: the wave has L = c^2/(32 pi G) [h'^2 - c^2 (del h)^2] - (1/2)K h^2. Same answer.
- With K = kappa hbar c/a^4: weight x c^2 = sqrt(16 pi kappa) hbar c l_P/a^2 = 5.98 hbar c l_P/a^2 for kappa = 0.7117.

Limit used: **1.92e-23 eV (90%)**, LIGO-Virgo-KAGRA GWTC-4.0, 83 events [R, arXiv 2603.19020]. Older: 2.42e-23 as quoted for GWTC-3 in arXiv 2607.11764 [R], 1.27e-23 in the first GWTC-3 paper [M]. Planets: 3.6e-23 (99.7%) [R]. The sky-sized limits (about 1e-32 to 1e-33 eV) hang on a model and would add roughly 20 digits; not used. I found nothing newer than GWTC-4.0 for the wave limit.

| a (m) | K (J/m^3) | w0 (1/s) | weight (eV) | over 1.92e-23 | digits in the square | c/w0 (m) |
|---|---|---|---|---|---|---|
| 3.5e-29 | 1.50e88 | 2.37e31 | 1.56e16 | 10^38.9 | 77.8 | 1.3e-23 |
| 3.7e-31 | 1.20e96 | 2.12e35 | 1.39e20 | 10^42.9 | 85.7 | 1.4e-27 |
| 1e-31 | 2.25e98 | 2.90e36 | 1.91e21 | 10^44.0 | 88.0 | 1.0e-28 |

The number set by hand is K itself, so the digits are those of the square. An energy view: a wave with h = 1e-21 at 100 Hz carries about 5e-12 J/m^3; at 3.7e-31 m the stretch would cost 6e53 J/m^3, 10^65 times more. Such a wave could not run at all; it would die out within c/w0.

## 3. Is "weight" the right word?
**Yes as an equation for the two crosswise waves, once the first-order part has been cancelled in a stated way. No in the sense of a heavy particle in Einstein's flat space.**

a) First order (pressure). Swelling: E goes as volume^(-1/3) [C], so the noise pushes with p = +rho/3, like warm light, NOT p = -rho. Two consequences:
 - One "cosmic constant" cannot cancel it. It takes two hand terms: a volume term Lambda = E0/3 and a fixed cost per cube C = -4E0/3 (a negative weight per part). [D]
 - Uncancelled, empty space would swell or shrink at sqrt(8 pi G rho/3c^2) = 1.6e35 /s at 3.7e-31 m, as fast as w0 (2.1e35 /s). There would be no still background on which to speak of a weight.
 - **The canceller decides the second-order number.** Volume only: 0.712. A canceller built as sum g_ii: 1.508. Built as sum g^ii: -0.084, a runaway instead of a weight. [D, C] So 0.712 means "with a pure volume canceller". The size, order 1, is firm; the factor and even the sign are not predictions.

b) Mere change of coordinates. An even stretch h is flat space in other coordinates. Here it costs K h^2/2 all the same. That is the heart of the matter: the freedom to change coordinates is the only known reason for gravity's waves to have no weight, and the rows break it. A weight is then allowed, so the noise makes one.
 - Order of limits: at exactly q = 0, letting the parts shift would undo the stretch. At any q other than 0 a crosswise wave cannot be undone by shifting parts, as a shift only makes pieces lying along q. So the bill stands for q -> 0 even if the parts are free to shift. [D]
 - Coordinate-only ripples cost the same K, so more breaks than the waves: Einstein's law then demands that light's stress on the rows be balanced by itself (del_j T_ij = 0), which the rows do not guarantee.
 - Newton's law breaks too. With B the stiffness against swelling (B = 4E0/9 = 1.06 after cancelling): phi = -GM [1/r + b w0^2 r/(2c^2)], b = 9B/(3B+4K) = 1.58. [D, taking the rows as even in all directions] The extra push beats Newton beyond about c/w0 = 1e-27 m. So the bill would show in falling apples long before it showed in gravity's waves. My b agrees with the general formula in Dubovsky, Tinyakov and Tkachev when their m0 and m4 are put to nought [R + D].

c) Slowness. K is the still-standing answer; it holds if the shape changes slowly against the waves that carry the noise (k about 1/a). w0 a/c = 2.8e-6, 2.6e-4, 9.7e-4 for the three widths. Good. Only light waves longer than the gravity wave fail this, with a share of about (w0 a/c)^4 or less.

d) At wave number q and frequency w, for real light with the wave along z [C]: K(q,w) = K0 + 0.067 (qa)^2 - 0.043 (wa/c)^2. For real waves (qa below 1e-30) K0 is everything.

e) Slope terms are not a weight but do matter once K0 is set to nought. On a lawful cutoff the two numbers would be equal. Here they differ by 0.024, so gravity's waves and light differ in speed by 8 pi x 0.024 (l_P/a)^2 = 1.3e-13, 1.1e-9, 1.6e-8 for the three widths, against the measured -3e-15 to +7e-16 (GW170817 with its gamma flash [M]). A second hand setting of about 2, 6 and 7 digits. The coefficient hangs on how the ripple is laid on the links (changes of order K/12 are easy); size 0.01 to 0.1 is safe.

f) What it is not: only 2 waves carry it, not the 5 of a heavy spin-2 particle; it has a rest frame, the rows; and it differs with polarization and direction (see 4). Best name: **a shear stiffness of empty space, which for the crosswise waves acts like a weight.** It is the same formula as for a wave of gravity inside a solid with shear stiffness K.

## 4. The slanted stretch
g = exp of s(xy+yx): g^xx = g^yy = cosh s, g^xy = -sinh s. Costs [C]:

| how the slant is laid | result |
|---|---|
| 2 g^xy sin kx sin ky (both diagonals, opposite signs) | K = 0.7723 |
| same, times 1+t(X+Y)/4, t = 0.25 / 0.5 / 1 | 0.7616 / 0.7486 / 0.7156 |
| half-angle form (needs far or doubled links) | 0.5867 |
| only the diagonal that carries positively | no square law: a KINK, E = E0 - 0.364 abs(s) |
| sharp-edge law w^2 = g^ij ki kj up to the zone's edge | slant 0.766, stretch 0.863 |

- Why it hangs on the laying: links along x and y do not feel a slant at first order. It needs extra ties (diagonals), and infinitely many choices agree for long waves. The noise sits at k about 1/a, just where they differ. The same freedom exists for the stretch.
- The kink case has no weight at all: the square shape is a peak and space would slant by itself.
- Turning by 45 degrees changes stretch into slant. So for a wave along a cube axis the two polarizations have different weights (0.712 against 0.772: 4% apart in weight). It is not one number but at least two, each needing its own 78 to 88 digits. Setting one to nought leaves the other.

## 5. The other waves
- Electrons and their like count negative [C], per cube: Wilson's form K = -4.10 per Dirac field; plain form -0.7117 per field.
- Oddity worth knowing: ONE plain Dirac field per cube (w^2 = sum g^ii sin^2 k_i, 8 copies in long waves) cancels light's noise exactly for every straight stretch, since E(k) maps onto light at 2k. It does not cancel the slant (0.772 against 0.587), nor survive masses or charges. So an exact nought "by counting" can happen, but only for that toy.
- Known waves if all had the same law: 28 states of the light kind against 90 (96 with right-handed neutrinos) of the electron kind. Net -62 (-68) x 0.356 = -22 (-24). **Negative: not a weight but a runaway** at about 5.6 times the rate w0. So "noise resists the stretch" is true of light alone, not of the known list. [D, with the same-law assumption]
- Could the sum be nought by itself? Three conceivable reasons:
 1. Coordinate freedom: missing on such rows by build.
 2. A partner for every wave with the same w for EVERY shape (supersymmetry kept exactly by the rows): works, but partners are not seen.
 3. Luck in numbers: must hold for each of K stretch and K slant, at each order in the charges (corrections of 1e-2 to 1e-3), and for the masses: K shifts by -0.044 (m a c/hbar)^2 per two states [C]. For the heaviest known particle that is 1e-25 at 3.7e-31 m, so even a perfect massless cancellation leaves some 60 digits to pay, and the mass^4 piece about 35.
- Against the usual riddle of empty space's energy: same root (noise at 1/a), fewer digits (86 against 106 at 3.7e-31 m; 78 against 98; 88 against 108). But in kind it is WORSE in one way and BETTER in another. Worse: it comes in addition, as several separate numbers (energy, pressure, two or three stiffnesses, then slopes) where a lawful cutoff has one. Better: a reason that sets it to nought is known (coordinate freedom), while none is known for the energy. It is a bill one runs up by choosing such rows.

## 6. Who escapes, and why
a) **Liquid of parts: escapes, with a condition.** Neighbours change, so the energy knows only the volume and a slow stretch costs nought. Condition: no friction. If parts settled with ordinary loss in a time a/c, the friction K a/c would damp gravity's waves at 16 pi G eta/c^2 = 5.5e31 /s (at 3.7e-31 m). So it must be a liquid in its lowest state, answering without loss. [D for the formula, H for the liquid] A swelling cost and a rest frame remain.
b) **Smooth space with a lawful cutoff: escapes fully.** Noise = constant x volume. K = 0 for stretch and slant, slope terms equal. Only the usual riddle remains.
c) **Rows whose parts follow the shape: only if the ties follow.** Shifting parts with the same neighbours does not help for any q other than 0 (3b). That is a crystal, and a crystal gives gravity's waves exactly this weight. The neighbours, or the ties' strengths by true distance, must be redrawn.
d) **A net averaged over all patterns: depends on what is averaged.** [C, 3-D drawn nets of 300 parts, two waves per part]
 - Random points (no order), ties frozen: K = 1.107 +- 0.002. No escape; merely the same in all directions.
 - Same points, places kept, ties redrawn by true distance: K = -0.013 +- 0.007 (h = 0.9; 261 nets) and -0.02 +- 0.09 (h = 0.3). Consistent with nought. Exact reason: a random scatter squeezed at constant volume is again a random scatter.
 - Points that keep a least distance: frozen 0.835 +- 0.001; ties redrawn 0.42 +- 0.06. No escape, as the pattern of places remembers the old shape.
 - A sum over all nets redrawn afresh for each shape escapes. A frozen average does not.
e) **Neat, unmoving rows with smooth, longer ties: escape for free waves.** [C, D] Tie every pair by J = exp(-d^2/2s^2), d = TRUE distance in the shape g. For k below 1/s: w = c k; above, w levels off at sqrt2 c/s. K for the stretch:

| spread s/a | 0.6 | 0.7 | 0.8 | 1.0 | 1.2 | 1.4 | 2 | 3 | 4 | 4.5 | 5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| K | +0.143 | +9.5e-3 | -1.1e-3 | -7.4e-5 | -9.8e-7 | -5.8e-9 | -1e-17 | -4e-39 | -4e-69 | -2e-87 | -1e-107 |

 - Up to 1.4 by direct sum; beyond by the closed form K = -(sqrt2/(16 pi^1.5 s^4)) (P^2 - P) e^-P, P = pi^2 s^2/a^2, which matches the direct sums within 3% from s = 1.0 on. The slant is smaller still (1e-89 at 4.5).
 - Reason: a sum of a smooth function over neat rows equals the integral up to exponentially small bits, and the integral knows only true distances. No number is tuned, only smoothness and reach.
 - The Newton trouble of 3b goes with it, as it is proportional to K.
 - The tail must be lawful too. Cutting the ties off sharply at distance R brings back an error of about exp(-R^2/2s^2), so for 1e-86 they must go on, ever fainter, to about 20 s = 90 widths, some 3 million ties per part. [D, an estimate, not computed] A modest saving is worth having cheaply: s = 1 already cuts the bill 10^4-fold, s = 2 by 10^17.
 - Price: those many ties; light's w bends at k about 1/s; the usual riddle and the pressure remain. Not shown here: real light (needs link fields between all pairs), electrons without copies, and charges. By head, loops of order n weaken the exponent to about 2P/n, so with charges a spread of 9 to 10 widths may be needed. [H]
 - It breaks the sheet's nearest-tie law, not the "neat" nor the "stands still". A long reach with a sharp edge does not help (0.86).
f) **Ways out that fail.** Letting only long waves feel the shape, cut sharply at an energy L: weight about 2e-4 eV for L = 1e12 eV, still 19 powers too much [C, coefficient taken as 0.1]. "Noise does not count": a rule that removes the noise separately for every shape works, but that rule IS the setting by hand, as one function; and noise inside atoms is known to fall like other energy [M].
g) **Gravity that is the rows' own doing: not hit in the same way.** There is no separate Einstein term to compare with. The noise is one part of the total restoring force. The question becomes: why has this wave no gap at all?
 - If the wave is an ordinary sound of the parts, h is itself a slope of shifts, so K h^2 gives its SPEED, not a weight. But such waves are not Einstein's crosswise waves.
 - If a law of the rows' own (like the one that keeps light massless on a net) forbids the gap, noise cannot make one.
 - If there is no such reason, the same bill comes back, with a natural gap of order hbar c/a. So the argument is then a test question, not a verdict. [D/H]

## 7. Verdict
1. It does not rule out "neat rows that stand still, gravity put in on top". It is a bill: at least two numbers (stretch, slant) set by hand to 78 / 86 / 88 digits at 3.5e-29 / 3.7e-31 / 1e-31 m, plus pressure and energy (98 / 106 / 108 digits, the usual riddle, but two numbers here), plus the speed match (about 2 / 6 / 7 digits), all to be repeated at each order in the charges.
2. It is a no-go only for someone who also forbids hand settings, or who insists that Einstein's law holds exactly with light on such rows and no counter-term. The latter is inconsistent as it stands, since light's stress on rows is not balanced by itself.
3. "Whoever made gravity" is wrong (6g). "Rows" is too broad (6e). "Resists" is right for light with nearest ties only; other waves and other ties give the other sign.
4. **Cleaner true sentence:** "Empty space whose parts keep the same short ties for good is stiff against shear, like a solid; a change of coordinates is then a real change, nothing forbids gravity's waves a weight, and light's noise alone gives one of about 6 hbar c l_P/a^2. If gravity obeying Einstein's strength is laid on top, that must be cancelled by hand to 78-88 digits, unless the ties follow true distance smoothly over many widths, or are redrawn, or a symmetry pairs the waves."

## 8. Print
All 8 allowed fetches were used, after my own work; each was read through a summarizer, not by eye. Search lists served only to find them.
- **LIGO-Virgo-KAGRA, GWTC-4.0 tests II**, arXiv 2603.19020: weight below 1.92e-23 eV. [R]
- **Crystal gravity**, arXiv 2109.11325: gravity's waves gain a mass in a crystal; length c^2/sqrt(16 pi G mu), mu the shear stiffness; described as a Higgs effect of the fixed frame. This IS my formula in 2, with noise stiffness in place of a crystal's. [R]
- **Dubovsky, Phases of massive gravity**, hep-th/0409124: general mass terms with a rest frame; leftover symmetries keep some settings safe. [R]
- **Dubovsky, Tinyakov, Tkachev**, hep-th/0411158: two crosswise waves of mass m2, no vector waves, extra Newton term growing with r. Matches 3b and 3f. [R]
- **Collins, Perez, Sudarsky, Urrutia, Vucetich 2004**, gr-qc/0403053: a cutoff with a rest frame gives percent-size breaking at low energy unless finely set. Same logic, applied to speeds of matter waves; no word on a graviton's mass, nor on a lattice as such. [R]
- **Closed-string self-energy on the worldsheet lattice**, arXiv 1206.5554: a lattice regulator gives the graviton a finite false mass unless the scheme is adjusted. A string sheet, not space as rows; closest find for "lattice gives a graviton mass". [R]
- **"A way to constrain a graviton mass from astronomical observations"**, arXiv 2607.11764: the list of limits. [R]
- **Rubakov and Tinyakov review**, 0802.4379: fetched, but the part needed was cut off. Nothing taken from it.
- From memory only: Caracciolo, Curci, Menotti, Pelissetto (stress of light on a lattice needs several hand-set coefficients, as translations are broken; the nearest textbook form of points 3a and 4); Karsch's coefficients for uneven lattices; Burgess and others on loops changing the graviton's law with matter that breaks Lorentz's law; Bucher and Spergel on solid dark matter; Hawking 1966 on friction damping gravity's waves; Pauli's sum rules for noise.
- **Is it in print?** Every link is: shear stiffness to mass, broken coordinate freedom to mass, rest-frame cutoff to fine setting. The joined statement, with the number 0.712 hbar c/a^4 for light on cubes and the digit count, I did not find in a few searches. That is weak evidence of absence. Specialists would call it expected.

## 9. How sure
| point | sure | hangs on |
|---|---|---|
| K = 0.7117, E0 = 2.3876 | 99% | the sheet's law; pure volume canceller |
| factor 16 pi G/c^2 | 99% | Einstein's weak waves; matches print |
| table of weights and digits | 98% | noise counts as energy for gravity; no other waves |
| bill and not no-go | 95% | hand settings being allowed |
| canceller changes the factor and the sign | 95% | nothing further |
| stretch differs from slant; kink case | 97% | how the slant is laid |
| Newton's law broken beyond c/w0 | 85% | rows treated as even in all directions; matches print |
| speed mismatch of 0.01 to 0.1 x 8 pi (l_P/a)^2 | 80% | laying of ripples; limit from memory |
| known waves give a negative sum | 70% | all with a like law on the rows |
| escape by redrawn random net | 95% at q = 0, 80% at q other than 0 | free waves |
| escape by smooth ties, spread 4.5 widths, tail to 90 | 95% for a free wave without polarization, 55% for the real list of waves with charges | no test with real light, electrons or charges; tail estimated only |
| liquid escapes if free of friction | 80% | by head |

Files (in /home/user/audit57/run/K5): p1_rows, p2_check1d, p3_slopes, p4_reach, p5_nets, p5b_nets, p6_numbers, p7_cancel (.py, most with .out). Known flaws: the first Bessel check inside p1_rows printed nan (bad range) and is replaced by p2_check1d. In p3_slopes the printed "K0 light" (2.3035) counts the links' own part twice; taking one part (1.59173) off gives 0.71172. A and B do not depend on it. Total computing about 6 minutes, one thread each.
