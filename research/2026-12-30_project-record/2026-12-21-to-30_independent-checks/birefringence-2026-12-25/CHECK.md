# Does the x-ray laser result rule out the birefringence letter? (2026-12-25)

The coordinator asked for this check, not Grant. Reading and arithmetic only: nothing in AVE-Core was changed, nobody outside the project was contacted, no engine was run.

**Read in full:** the letter (`papers/2026_birefringence_letter/main.tex`, version 6, 10 July 2026), the registered prediction of 3 July, arXiv 2610.39867 (30 October 2026) and arXiv 2611.04531 (4 November 2026), both as PDF from arXiv's public mirror. A second checker then tried to refute every point; its corrections are in the text below.

## Answer

The comparison is sound. The letter's curve, the vacuum's permittivity falling as the square root of 1 - (E/Ec)^2 with Ec = 1.13e17 V/m, gives 700,000 times more flipped photons than the experiment allows at 95 percent. By the letter's own wording the result is not yet a formal kill, because two of its conditions are not met word for word.

| Question | Answer |
|---|---|
| Are 49 billion and 70,000 the same quantity? | Yes. Both count polarization-flipped x-ray photons in multiples of the standard prediction, which is the square of the ratio of the index differences. |
| Setup | The same: ReLaX pump, European XFEL probe at 8,766 eV, head-on, linear polarizations at 45 degrees, dark field. It is the letter's dark-field row. |
| Field | 7.7e21 W/cm2, 2.4e14 V/m. Above the letter's registered rows (1e21), inside its kill test (1e18 and up). |
| Channel | The flipped one. The limit is on it alone, and the long paper says that it therefore bounds vacuum birefringence. |
| Kill test as written | Number met as the letter defines it. Purity clause and the two named overlap certificates not met to the letter. |

## 1. Same quantity

- The papers' limit is N(seen)/N(standard) <= 7e4 in the flipped channel, and they equate it with the square of the index ratio (2610.39867, section IX C).
- The letter's 4.89e10 is (3.75 pi / alpha^2)^2, the square of its index ratio 2.21e5. I worked the standard index difference from the Euler-Heisenberg law by hand: 2 alpha/(15 pi) for a head-on pump at its peak field, as the letter has it.
- Both responses go as the pump's intensity and have the same shape in space and time. So the average over the carrier, the pulse, the focus and the dark-field path drops out of the ratio.
- In index terms the experiment allows 265 times the standard difference. The letter needs 221,000.
- The abstracts call it a limit on light-by-light scattering, and do not show the intensity or the channel. The full texts give both.

## 2. How far out

- The letter would put about 14,200 flipped photons on the detector each shot. Seen: 0.4649 with the pump on and 0.4636 with it off, over 2,751 shots.
- Factor 7e5 at 95 percent, 4e5 with the authors' own systematic error (limit 1.1e5), 2e5 at five uncertainties.
- Second line, my inference and not a published limit: the unflipped channel should show about 57,000 more photons a shot. Seen: 71 +- 131.
- The letter registers a second prediction: a photon-photon cross section 5e10 times the standard one at low energy, "a fourth testable consequence". The papers' headline limit is on just that, at 116 eV. No condition is attached to it. This is the cleanest way to say that the letter's curve is out.

## 3. The kill test, word by word

| The letter asks for | The experiment has | Met? |
|---|---|---|
| Pump on, 1e18 W/cm2 or more | 7.7e21 | Yes |
| Flip probability below 1e-8 at five uncertainties, "2e6 above the QED level" | 2.5e5 times the standard level at five uncertainties, so 9 times better in the letter's own units. The bare number 1e-8 is missed by 2.5 to 6 times if perfect overlap at 7.7e21 is assumed | Yes, as the letter defines it |
| Polarimeter at or below a leak of 2.4e-10 | The crystal alone leaks 6.4e-5 to 3e-4. With the dark field the whole instrument leaks 4.2e-12 of the probe, but the dark field also stops most of the signal, so the leak looks like a flip probability near 1e-7 | Not to the letter |
| Shots on a gas puff or a thin wire, in between the data shots, to show that the pump arrived | Focus measured before the run with the pump attenuated, and a camera on the pump's leaked light on every shot. No full-power target signal is reported | Not to the letter |
| Probe through plasma made by the pump, against the delay, to show the timing | A thin TiO2 screen before the run that the x-rays darken for the pump, and an arrival monitor on every shot | Not to the letter |

The letter says that without both certificates a null is "logged as an unwitnessed null and does not close the electric-sector hypothesis". Their purpose is met, though. By my own wave calculation nearly every shot would have to miss by about 200 fs, or 3.5 to 4 microns upward or downward, to hide the letter's signal. The beams were known to about 30 fs and 0.2 micron. The pump would have to be some 800 times weaker than stated.

The registered prediction of 3 July has no certificates and no 1e-8. It asks for a purity of 8e-11 and no signal near one in a thousand. Against that text only the purity clause fails.

## 4. What to correct in the post of 17:35Z

1. "By the letter's own kill test" is too strong as wording: see section 3. "By a factor of 700,000" is right.
2. "The vacuum's electric side does not give way at 1.13e17 V/m" goes beyond the data. The experiment ran 470 times below that field. It excludes this curve's first bend, the E^2 term. A curve that stays flat for longer, with an exponent of about 3 or more in place of 2, would pass. The letter allows only 2, so that would be a new model and not a rescue.
3. "0.6 micron and 14 femtoseconds" are how much the beams jittered from shot to shot, not how well that was tracked, which is about 0.2 micron and 30 fs.
4. "49 billion" is the value of the current version. The registered table of 3 July has 3.7e14 and the first timestamped letter about 2e11. All are out.

## 5. Two things to know about the letter itself

- **Was it before the data?** The letter says that it was fixed "before any pump-on data exists". Two public talk abstracts by the experiment's first author, for 29 January 2026 (GSI workshop) and 29 June to 3 July 2026 (Edinburgh), already describe a campaign with "the ReLaX IR laser as the pump" and announce its results. Neither gives a run date or says "pump-on", and the papers give no date either. What can be shown is that the letter came before the publication, not before the run.
- **Its angle factor.** The letter gives its own signal the factor (1 - cos)^4 for the collision angle. Its law, which reads the electric field only, has no such factor. That changes nothing head-on.

## 6. What is left standing

- Read as a bound on this one curve, Ec has to be above 3.3e18 V/m at 95 percent (2.4e18 at five uncertainties). That is above the field at which pairs are made, 1.3e18 V/m.
- The static-magnet nulls (PVLAS) neither help nor hurt: the letter predicts zero there.
- One physical way out would be a magnetic side that bends as much as the electric side, so that both cancel. The letter shuts that door itself (its section II C, "no rescue"). Using it now would be a change after the data.

## 7. Limits of this check

- One experiment, two first versions of preprints, and a predicted count that rests on the authors' simulation. My own simplified calculation with ideal lenses gives 28 times more signal than theirs, which would exclude the letter more strongly. It does not confirm their normalization.
- The talk abstracts were read through a page reader that quotes short pieces only.
- What to do with the letter is for its authors.

Files: `ratio.py` and `darkfield.py` (own code), `challenge/` (the second checker's code).
