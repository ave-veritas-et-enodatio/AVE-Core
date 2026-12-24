# The matched surface: does light stay free on it, what does the charge's field do, and does the one light electron survive? Definitions and tests

**Date:** 2026-12-24, 18:18Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Nine lines, numbered on from Q198. **None is worked by script at this commit; section 4 says what is expected by head.** Paper only: levels of waves on fixed surfaces, static fields, counting. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* waves, light and a charge's field on one smooth surface that runs through all voxels and ports. *Where:* bulk, alike at every voxel. *How fast:* at rest, near one operating frequency; light at long waves. *How strong:* small signal; the charge's push to first order. *Depends on our net:* the numbers do; three nets are tried.
**Inputs, named as his ruling asks.** Planck's constant, light's speed, the unit of charge, the electron's weight.
**Put in by hand:** the two-part wave with spin tied to motion, exclusion's sign, a half-full sea, and what light is on the surface (section 2).
**Labels.** *Grant*: his words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Bookkeeping*: could not have failed.

---

## 1. What was asked

*Grant*, by a tap at 18:12Z on a card asking what to do next about the matched surface: "Test the matched surface". The card said: on paper, with the tests fixed first, I check whether light stays free on it, what the charge's field does, and whether one light electron survives. A go-ahead for this step on paper, not a ruling.

In the last step every fixed line failed. The matched surface, on which voxels and gaps are alike, was found after. So this is its first test.

*Grant*, typed at 18:12Z: "So we need a trap that creates an LC tank? Thats impedance matched for stability vs the bulk 376.73ohm?" A question, not a ruling. My answer: a tank yes; matched to the bulk no, since a matched load gives up its energy. The electron's own figure, Planck's constant over $2\pi$ and over the charge squared, is 4,108 ohms, and the bulk's on the same footing is $376.73/4\pi=30$ ohms; the ratio is 137. What is matched here is voxel against gap. In circuit words the surface is a line of like sections, and a small mismatch between them opens a stopband whose edge is the electron's weight.

## 2. The model

- **Films.** A *film* is a surface with the same mean bend everywhere, as a soap film has. *Standard:* the bend is the difference of pressure between its two sides over twice its tension; a separate ball of radius 1 has bend 1, and with equal pressures the bend is nought. *Four-port film*: on the four-port net, made for a chosen share of space inside the voxels. *Three-port film*: on our own net. *Eight-port film*: a net on which voxels and gaps are not alike. The film is only a way to say which surface is meant. That the medium has a tension is not claimed.
- **Lengths** are in voxel radii, meaning half the cube root of the space per voxel.
- **The wave** is that of the last step: rate $-i\,\sigma\cdot(n\times\nabla)+H$, with $n$ the outward direction and $H$ the mean bend.
- **Light.** His ruling is that light rides the surfaces of the voxels. I read it as follows, and it is *mine*: the electric part lives on the surface only, which stores it like a sheet of capacitor; the magnetic part threads voxels and gaps, alike on both sides. Then a wave's rate squared is the ratio of the electric store to the magnetic one over all currents on the surface that pile up no charge. The *speed formula*, by head: speed squared is space over surface area, times three halves, in units of the sheet's store and the space's magnetic constant.
- **Surface only.** The stricter reading, with the magnetic part held on the surface as well, is tried beside it.
- **The charge's field** is the static electric part, on the surface only.
- **The push** is what the charge's field does to the electron's own level through exclusion with the half-full sea (exchange), to first order. *Strength* is the charge squared over the sheet's store, times the voxel radius, over the surface speed.

## 3. What would count

Light has to come out as two waves that start from nought, with one speed, and no third. The field has to be Coulomb's. The push has to leave the level at nought when the sides are alike, and only scale a small weight, not add to it. If the push adds a level by itself, the tiny weight has to be held against it by hand, and the matched surface is no better than the store and ports were.

## 4. Expected by head before this note was fixed

- **The level is the bend.** A spin that points the same way everywhere has no slope, so the wave's rate acts on it as the bend alone. On a film that makes it an exact level: **the electron's rest rate is the surface speed times the mean bend.** That holds for a separate ball (1) as for a film with no bend (0), on any net and whether or not the two sides are alike. So Q199 and the first part of Q200 can hardly fail; they check the method.
- That takes the last result further. There matched sides were the reason; here equal pressure on both sides is enough. Whether the push spoils it when the sides are not alike is Q206, and I do not know the answer.
- The top speed is two thirds of the surface speed. If that is to be light's speed, the electron's weight asks for a bend with a radius of one and a half times the electron's own length, $5.8\times10^{-13}$ m. So the electron's own length would be a bend of the surface and not a grain.
- **Light, surface only:** one free wave and not two, plus four dead ones for each repeat. So the strict reading fails as light. **With the magnetic part threading both sides:** two; a third, in which the field stands across the surface, should be lifted by the flux it drives along the voxels.
- **The field:** *standard*, Coulomb's law with two thirds of the surface taking part. Can hardly fail.
- **The push with sides alike:** by the trade of voxels for gaps it has to vanish. A check of the method.
- **Not known:** Q205, Q206, how close Q207 is, and whether the three-port and eight-port films have other light places.
- **A mark against, already:** the electron's top speed comes from the surface speed and light's from the sheet's store. Nothing here ties the two.

## 5. The lines, fixed before any is worked by script

- Q199: "bend: on the four-port film made for shares inside of 0.50, 0.45 and 0.40 the lowest level at the middle equals the film's bend to within 0.01, and at 0.50 both are below 0.01"
- Q200: "not the share: on the eight-port film with no bend, whose two sides are not alike, and on the three-port film with no bend, the lowest level at the middle is below 0.02, exactly four levels meet there, and no place in the repeat further than 0.4 from the middle has a level below 0.1"
- Q201: "light: on the matched four-port film, at 0.1 from the middle in three directions, the two lowest rates agree with each other and with the speed formula to 2 per cent, and the third is at least five times as high"
- Q202: "surface only: with light's magnetic part held on the surface as well only one free wave is left, with the square root of two thirds of the surface speed to 1 per cent"
- Q203: "the charge's field: for a charge spread evenly over a repeat, at 0.2 from the middle, the field times the square of that distance is alike in three directions to 1 per cent and equal to the value for two thirds of the surface to 2 per cent"
- Q204: "the push with sides alike: on the matched four-port film the push adds less than 0.002 of the strength to the level"
- Q205: "the push on a small weight: on the four-port film made for a share of 0.45 the push, at the measured strength of the charge, raises the level, and by less than a tenth of itself"
- Q206: "the push with sides not alike: on the eight-port film with no bend the push adds to the level at least ten times what it adds on the matched four-port film"
- Q207: "inertia and magnet: on the four-port film made for a share of 0.45 the inertia is the level over the square of the top speed to 5 per cent and the magnet is that of g = 2 to 5 per cent, and both differences are smaller on the film made for 0.48"

**What each outcome would show.** Q201 failing: the matched surface has no proper light, and is out. Q203 failing: no Coulomb's law, and it is out. Q204 failing: the symmetry does not protect the electron, and the reason for the matched surface is gone. Q205 failing: the electron's weight is mostly push. Q206 *holding* means that equal pressure alone is not enough and the two sides have to be alike; Q206 *failing* would be good news for the film.

**What it cannot show.** Why the two sides would be alike, or why not quite. Why the electron's top speed would be light's. Where the wave, exclusion and the sea come from.

## 6. Sources

From the branch:

- `research/2026-12-24_round-voxels-joined-by-smooth-necks-give-no-light-electron-and-a-surface-on-which-voxels-and-gaps-are-alike-gives-exactly-one_result.md`:19: "shifting by half the repeat trades voxels for gaps and turns every level into its opposite."
- `research/2026-12-24_round-voxels-joined-by-smooth-necks-give-no-light-electron-and-a-surface-on-which-voxels-and-gaps-are-alike-gives-exactly-one_result.md`:77: "Whether light is free on this surface, and what the charge's field does there."

