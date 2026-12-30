# Sheet I
S sure, L likely.

## I1. Weight
Gravity's action for a wave h_ij: (c^2/64piG)[h'^2 - c^2(grad h)^2]. Parts at rest are strained by h/2, storing mu h_ij^2/4. Hence

**w^2 = c^2k^2 + 16 pi G mu/c^2**; weight = hbar sqrt(16piG mu)/c^3; **reach = c^2/sqrt(16piG mu)** (steel: 5e15 m). In print: 2109.11325, 2609.05639. (S)

* Shear stiffness alone, IF mu is taken at fixed volume in the squeezed state. With raw constants from the unsqueezed state, mu = C44 - p. Fluid pressure gives none. Cubic solids have two stiffnesses, so weight depends on direction and swing. (S)
* Inertia drops out: the wave doesn't push an even solid. Indirectly, shear waves no faster than light need mu <= rho c^2 + p, so weight^2 <= 6(1+p/rho c^2)H^2, H being the expansion rate from the solid's own density. Unless that density is cancelled, the weight hides in the expansion. (S)
* A solid giving way in time tau: mu -> mu(-iw tau)/(1-iw tau). Slower than the swing (w tau>>1): full weight, faint fading. Faster: no weight, only friction, eta = mu tau. (S)
* So "always" holds for an endless solid with mu>0 at the wave's beat. A small finite piece merely keeps its shape.
* Weight < 1.27e-23 eV/c^2 (LIGO, from memory) gives mu < 1.0e10 Pa.

## I2. Can it hide?
Core (S): the same mu sets the solid's shear-wave speed, c_T^2 = mu/(rho+p/c^2). An ordinary solid stiff to long shear yet unseen is a contradiction.

| Case | Verdict |
|---|---|
| mu trimmed to 0 by pressure | By hand; then no long-wave stiffness at all |
| Inner volume-keeping relabelling | Natural, but it IS a fluid. Rows have only the whole-number version, which doesn't forbid mu |
| Time-dependent inner shift | Doesn't forbid it: stills the solid's own waves, leaves gravity's weight (Dubovsky, hep-th/0409124, from memory) |
| Handed, or with spin | Doesn't forbid it. Splits left from right; with spin the two k=0 beats multiply to the old weight squared |
| Supersolid | Lattice mu shows (1704.00322) |
| Own shear waves are gravity's | Displacement has helicity 0, 1, never 2. Tensor lattice models (Gu-Wen, Xu): masslessness natural, w = ck trimmed, full gravity not shown (L) |
| Points painted on space (dust) | Natural, no weight; but nothing holds them |
| Gravity couples only to things in the parts | By hand, inconsistent: rows take kicks, but massless gravity needs a kept source |
| Stiffness from the waves' noise | Shows. Free-running gas: weight^2 = 16piG p/c^2 for passing waves (Flauger-Weinberg). Lorentz-symmetric vacuum noise: none, natural. Noise cut off by rows, if links feel lengths: mu = 0.36 hbar c/s^4 in the model wave, 1e98 Pa at s=1e-31 m, reach 1.5e-28 m; needs cancelling (L) |

Loophole (L): forbid uniform strain energy, keep bending stiffness kappa(grad strain)^2. Weight zero; wave speed shifts by the fraction 8piG kappa/c^4. Not stiff to even shear, not natural for plain rows.

## I3. "Melted"
False as worded (S). Four things:
1. **Same energy after a whole-part slip:** every perfect crystal. Not melted.
2. **No barrier all along the slip:** stiffness to THAT shear is zero (the barrier's curvature). Melted in that shear only.
3. **Dislocation free to move:** a perfect crystal keeps mu, since one line gives strain b/L -> 0. A finite density of free, unpinned lines flows.
4. **Dislocation free to make** (free energy per length <= 0): lines fill the bulk; melted, unless pinned.

1 implies neither 3 nor 4; 2 implies both in that plane; 3 doesn't imply 4.

Exact condition: (1/V) d^2F/d(strain)^2 -> 0 for every volume-keeping shear, size to infinity first, then strain to zero; equally mu(k=0, w->0)=0. Lost Bragg order is no test: glass is stiff.

Stiff at beat nought:
* Supersolid, vacancy flow: yes (vacancies carry no slip).
* Superlubric: each body yes, the joint no; drag at finite speed.
* Sliding charge wave: host yes; dirt pins it.
* Columnar, smectic, sliding layers: some shears only.
* Quantum nematic: no; quantum smectic: partly.
* Pure helium-4: one shear nearly vanishes (1211.2976).

Rows needn't slip to keep momentum: a stiff solid passes kicks on as stress.

## I4. Viscosity
Energy fades at rate 16piG eta/c^2, amplitude at half that: **h ~ exp(-8piG eta D/c^3)**. (S) At D=1e25 m:
* one e-fold in amplitude: **eta < 1.6e9 Pa s**
* 10% loss: 1.7e8 Pa s.

Needs w tau<<1; otherwise divide by 1+(w tau)^2. At 100 Hz, eta=1.6e9 then needs rho c^2+p above 1e12 J/m^3, 1e21 times critical.

**1803.11397:** beta = 16piG eta (c=1) < 6.75e-4 per Mpc, 95%, for fluid filling the universe. No eta quoted; converts to 1.8e8 Pa s. Flaw: six of seven events have no light distance. I rebuild its number exactly by fixing true distances at the wave-read ones, which assumes no fading. Only GW170817 (1.3e24 m) tests it: 1.4e-2 per Mpc, **eta < 3 to 4e9 Pa s**. So "not seen to fade" over 1e25 m is weak.

## I5
* "A solid that fills space and resists slow, even shear gives gravity's waves a weight, hbar sqrt(16piG mu)/c^3, set by that same shear stiffness."
* "Rows that look the same after slipping a whole part are any crystal; they've melted only if an endless piece has no stiffness against any slow, small shear."
