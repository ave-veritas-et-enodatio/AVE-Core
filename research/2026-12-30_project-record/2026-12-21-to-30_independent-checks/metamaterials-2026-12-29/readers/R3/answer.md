# R3: a pumped line
w, W in rad/s; k, K wave numbers; growth is of the swing (energy: double). Programs: checks.py, numbers.py. I didn't know the checked answers.

**1. In step.**
- Ohms only: waves k and -k grow as a pair, any direction, at w = W/2. Rate dW/4, off-center sqrt((dW/4)^2 - (w-W/2)^2), zero beyond |w-W/2| = dW/4. One phase grows, the other shrinks. Next band w = W: d^2 W/8.
- Pace only: nothing, at any d.
- Capacitor only: ohms and pace each swing d/2, so dW/8.
- Matrices agree (d = 0.1: 0.02506, 1e-15, 0.01254 W). Sure.

**2. One pass.** n = exp(pi d^2 w/(4H)) - 1. Small when d << sqrt(4H/(pi w)) (3.0e-17 for visible); then n = pi d^2 w/(4H). Products agree to 0.3%. N quanta already there become (1+2n)N + n. Needs H << w, d << 1. Sure.

**3. Dark sky.** n = (nu I_nu) lambda^4/(2hc^2); d = sqrt(4Hn/(pi w)).

|light|n|d below|
|---|---|---|
|0.608 um, 11.16|1.28e-17|1.08e-25|
|unexplained 2.99 (2 sigma: 7.05)|3.4e-18 (8.1e-18)|5.6e-26 (8.6e-26)|
|1 GeV|1.4e-56|1.6e-49|
|100 GeV|2.3e-65|6.5e-55|

(Fermi 2015 fit, model A, about 30% uncertain.)

- Count per wave survives redshift. But light seen at w was made at (1+z)w = W/2, with that day's H. Today's H is right only for the blue edge, made now.
- In step everywhere isn't needed: a pass lasts 1/sqrt(Hw) = 12 s, so 12 light-seconds is ample. Smaller patches, if much bigger than the wavelength, give the same average while n << 1.
- Hardest limit: the highest frequency, W/2 itself, since n_sky falls about as nu^-4 (unless the sky is opaque there).
- Parts' beat, W = c/s: quanta of 1.6e5 J (1e24 eV). P = hbar d^2 w^5/(4 pi c^3) = hbar c^2 d^2/(128 pi s^5) = **2.4e135 d^2 W/m3**; H drops out. (If "beat" means 2 pi c/s: 9800 times more, but then half of it lies above a simple line's top, 2c/s.)
- That light should hit background light and cascade to GeV-TeV gammas. Constant P collects for 0.21/H:

|sky|P below, W/m3|d below|
|---|---|---|
|all light|2.6e-32|3e-84|
|oldest light's shape, 6e-5|2.6e-35 at best|1e-85|
|gammas, 0.8 to 5.8e-7 eV/cm3 (from memory)|1.4e-37 to 1e-36|**0.8 to 2e-86**|

Gammas win. The absence of 1e24 eV air showers gives about the same (rough guess). The oldest light wins only if the pump stopped early.
- Running pattern, wave number K: ohms-pumping scales by (1 - c^2K^2/W^2)^2, zero for patterns slower than light. Cells beating at random: 0.004 of the power, d limit 16 times looser.

**4. "Nothing ever grows" is false.** It's true in step, and on a one-dimensional matched line unless the pattern keeps up with the wave. Exceptions:
- Pattern speed within c(1 +- a), a the pace swing: energy grows as cosh(aWt), peaks as e^(aWt), narrowing. Noise light too, like a horizon at hbar a W/(2 pi k_B) (Horsley and Pendry, arXiv 2302.04066; title seen only).
- In three dimensions, any uneven pattern faster than light: slanted pairs grow at (aW/4)(cK/W)^2 (matrices agree). Power: 8/15 (cK/W)^4 of the in-step ohms value.
- Pace +h along x, -h along y: waves along z see ohms swinging h, rate hW/4.
- Electron, rest energy M fixed, E = W/2: turning rate (aW/4)M pc/E^2 (checked). Fills at one, no runaway.
- Gravity's and spinless waves: when sizes swing, not just clocks (5).

**5. Growing space.** Yes for light: pace c/a in stretched coordinates, ohms fixed, no quanta (bar tiny quantum corrections, charges, lumps).
- Not for gravity's waves or a plain spinless wave: ohms go as 1/a^2 (Grishchuk 1974). Only waves longer than about c/H notice.
- Not for an electron: weight spoils it, but the number made is about exp(-10^39). Weightless halves are matched.
- Steadiness: d ln Z/d ln a = (2.6 +- 3.6)e-9; below 1e-8 at 2 sigma.
- Clocks measure only alpha = Z e^2/(2h): the ohms in units of h/e^2, the only ohms with meaning. Plain ohms need e and h fixed. It covers slow drift, now, here: nothing on fast pumping.

**6. Gain and loss.** Spread evenly, gain fully inverted, loss cold: n = g (energy e-folds; 2g for swing e-folds). Lumped: gain first 1 - e^-g, loss first e^g - 1. Worse inversion or warm loss adds more. Sky: g < 1.3e-17 (unexplained: 3.4e-18, 2 sigma 8e-18) over the whole path. Sure.

**7. Near the Earth.**
- d = 2.6e-8 if the factor is 1. Unmatched, in step: 1.6e120 W/m3, 1.8e141 W in Earth's volume, before runaway.
- Under 4.7e13 W: leftover ohms swing below 4.3e-72, 1.6e-64 of d.
- **Premise off.** In step gives no lean. For a pattern at speed bc I find (with - against)/c = (z^2 - a^2) b/(1-b^2), z the ohms swing (checked). The square holds, except |1-b| up to about d: first order. Capacitor alone: no lean. At b = 0.5, a = 3.2e-8.
- What saves it is running **slower than light**: no light from noise, matched or not. Faster, matching doesn't save it (b = 2: 8e118 W/m3).
- Rough: a sharp-edged region still makes about 1e103 W; it must fade over many cells.

**Would change this:** odd light behavior at 1e24 eV, other s (P goes as s^-5), an unsteady pump.
