# Sheet E: how well is it measured that all energy pulls alike? (independent reader, 28 December 2026)

## Read this first: this reading was not fully blind
At the very start I typed a version check, `python3 -c "import numpy"`, without `-I`, while standing in `/home/user/audit51/rerun/scripts`. That folder has a file `numbers.py`. Python took it for its own module and ran it, and its printout appeared on my screen. I didn't look for it and opened no file there, but I saw it. It looked like the project's own sums. What bears on this sheet:
- a line dividing the Moon limit 3.9e-14 by the Al/Fe difference in binding (result about 8e-11);
- a line on the 92 mg source mass;
- some energy steps of clocks and lasers;
- two lines on the natural spread of the Earth's energy.

The slip also left `__pycache__/numbers.cpython-313.pyc` in that folder. I left it there.
I used none of those lines as input. My sums come from my own scripts in `/home/user/audit51/run/E_work/`. But **my Al/Fe binding figure (7.9e-11) and the use of the 92 mg mass can't count as independent agreement.** The rest of this sheet wasn't in that printout.

## How I mark things
[Q] read as a quotation. [S] read as a summary by the page-reading model. [T] title only. [M] memory, not checked today. [O] own reasoning or own sum.
I used all 14 page fetches. "x" is always the share of one kind of energy that does NOT pull.

**One thing comes before all numbers [O].** If every kind of energy missed the same share x, nobody could ever see it: it would be counted into Newton's constant. All limits are on DIFFERENCES between kinds.

---

## 1. The best limits

### Different stuff falls alike (being pulled)
| Pair | Result | Source |
|---|---|---|
| titanium / platinum, satellite | (-1.5 +- 2.3 +- 1.5)e-15 | MICROSCOPE, 2209.15487, Sept 2022 [Q] |
| platinum / platinum (check pair) | (0.0 +- 1.1 +- 2.3)e-15 | same [Q] |
| Earth / Moon toward the Sun | (-2.1 +- 2.4)e-14 | Biskupek and others, 2012.12032, Dec 2020, read in the table of 2609.15303 [S] |
| same, newest | (0.9 +- 3.2)e-14 and (0.5 +- 3.6)e-14 | 2609.15303, Sept 2026 [Q] |
| rubidium in two inner states | (1.0 +- 1.4)e-9 | Rosi and others, 1704.02296, April 2017 [Q] |
| antihydrogen | 0.75 +- 0.13 +- 0.16 of g | ALPHA, 2023 [M]; I found no sharper value |

I found nothing newer than MICROSCOPE that beats it.

### Kinds of energy (being pulled)
Nobody publishes a full list, so I worked out how much the two MICROSCOPE metals differ in each kind and divided. I used a cautious cap of 7.0e-15 (centre 1.5 + 2 x 2.75). It holds only if two misses don't cancel by accident. [O; formulas from memory; script `fractions_energy.py`]

| Kind | Difference Ti alloy - Pt alloy (share of rest energy) | x is below |
|---|---|---|
| nuclear binding, total | 7.6e-4 | 9e-12 |
| electric energy in nuclei | 2.0e-3 | 4e-12 |
| rest energy of electrons | 3.1e-5 | 2e-10 |
| motion / binding of electrons | 2.1e-6 | 3e-9 |
| vacuum correction to the electric energy in nuclei | 9e-6 | 8e-10 |
| weak force | about 2e-11 (two terms nearly cancel) | 3e-4, uncertain by some factors |
| heat at room temperature | 6.9e-13 | 1e-2 |
| zero-point shaking of the lattice | 7.9e-13 | 9e-3 |

In print for comparison: motion of electrons, 6e-6 (Be/Cu) and 6e-7 (Al/Pt); electric energy in nuclei, 4e-10. Carlip, gr-qc/9909014, Sept 1999 [S]. My figures are stronger mainly because MICROSCOPE is several hundred times sharper than the data he had.

Heat in the Sun gives a better handle [O]. The Sun's pull-to-inertia ratio is tested through eta = (-6.6 +- 7.2)e-5 (Genova and others, Nature Communications 2018 [Q]). The Sun's own-gravity share is 3.5e-6 [M], and its heat is about half of that (balance rule). So x(heat) < about 4e-4, if it isn't hidden by a miss in gravity's own energy.

### Gravity's own energy (being pulled)
- Moon: share differs by 4.45e-10 between Earth and Moon [S, 2609.15303]. 6.9e-14 / 4.45e-10 gives **x < 1.6e-4**. Direct values of eta: (-0.2 +- 0.7)e-4 [S, 2609.15303] and (-6.6 +- 7.2)e-5 (MESSENGER).
- Pulsar in a triple system: |Delta| < 1.5e-6 or < 2.3e-6 (95 percent), depending on how the slow timing noise is handled. 2411.10066, Nov 2024 [Q]. Earlier: 2.6e-6 (2018) and 2.1e-6 (2020) [S]. Own gravity is 10 to 15 percent of a neutron star [M], so **x < about 2e-5**. This is the best one.

### Energy on the move, energy changing its form
- Light being pulled: bending and delay fit to 2.3e-5 (Cassini, 2003) [M].
- Light, neutrinos and heat as SOURCE: early universe only. Number of light species 2.99 +- 0.17 (Planck, 2018 [M]). Sum: 0.227 x 0.17 / 1.69 = 2.3 percent on the pull of all radiation (one sigma), about 4 percent if put on light alone [O].
- The Sun loses pull while it shines. Measured: (-6.13 +- 1.47)e-14 per year. Expected: light 6.79e-14 plus wind, together (9 to 11)e-14. MESSENGER [Q]. The gap is 3 to 5e-14, or 40 to 70 percent of the light part, and could also be a drift of Newton's constant. So that lost light takes its pull along is checked **only roughly** [O].
- Double pulsar: the shrinking orbit fits the wave loss to 1.3e-4 (2112.06795, Dec 2021 [T, number M]). That checks the energy bill, not the pull of the waves.
- Merging black holes, GW250114: 65.7 (+0.8/-0.9) suns before, 63 +- 1 after (2512.04593, Dec 2025 [Q]). Both numbers come from one fit of the whole signal, so this is no independent weighing. For the energy that left I'd claim no better than some tens of percent [O].

### Does what pulls equal what is pulled?
- Moon, aluminium against iron: **3.9e-14** (Singh and others, 2212.09407, Dec 2022 [S]). It leans on a model of the Moon: iron-rich mantle, aluminium-rich crust, a 14-degree offset. Earlier: 4e-12 (1986).
- My division [O]: electric energy in nuclei x < 5e-11; binding x < 8e-11 (see the note at the top); motion of electrons x < 1e-7; weak force about 1e-3; heat about 4e-2 (formal only).
- Laboratory without a Moon model: Kreuzer 1968, 1e-5 [S] (I remember 5e-5 [M]). With 5e-5, x for electric or binding energy is only < about 4 to 7 percent [O].
- General tables [M]: motion energy as source about 2e-2; gravity's own energy as source 4e-5; inner energy as source 1e-8 (older Moon value).

### Quantum states and superpositions
- Rubidium, state 1 against the mix of both: (3.3 +- 2.9)e-9; cross term below 5e-8 (1704.02296 [Q]). This sounds sharp and isn't. The energy between the two states is only 3.5e-16 of the atom. So these tests would notice only if that energy pulled ten million times too strongly [O].
- **Clocks do it much better** [O, known argument]. A clock is an atom in a mix of two energy states, and its height shift measures the weight of just that energy step. Limits: 2.5e-5 (Galileo satellites, 1812.03711, Dec 2018 [S]); (4.3 +- 4.6)e-5 (optical clocks at different latitudes, 2611.27588, Nov 2026 [Q]); 9.1e-5 (Tokyo tower [S]). So an energy step in a superposition is pulled rightly to 2.5e-5.
- As SOURCE: nobody has measured the pull of anything in a superposition. I found only proposals [T]. The smallest source ever weighed is 92 mg of gold (2009.09546, Sept 2020 [T, number M]).

### Pressure as a source
- Radiation pressure in the first minutes of the universe: chi = 0.97 +- 0.06 (90 percent; Einstein says 1). 0707.3589, July 2007 [Q]. So about 6 percent. In a resting body the pressure terms cancel against the walls, so it can't be weighed from outside [M]. I found no laboratory number.

### The vacuum's energy
- What space as a whole shows: 5.3e-10 J per m^3, pushing apart [O from M]. A naive count for the electron field alone gives about 2e21 J per m^3. So at most 2e-31 of the naive count shows up in the pull. This is the one place where "all energy pulls" plainly fails, or the count is wrong.
- Energy between plates (Casimir): never weighed. At 100 nm it is 4e-7 J per m^2, or 1e-21 of two thin plates [O]. The Archimedes experiment aims at it (1511.04269; report of 2025 [T]). I found no result.
- Indirectly, vacuum corrections inside nuclei are pulled rightly to about 1e-9 (table above).

---

## 2. Where is there no good limit, and how large could a miss be?
| Kind | Room left |
|---|---|
| a share common to all energy | any size; can't be seen in principle |
| pull made BY a superposition | 100 percent |
| Casimir energy, directly | 100 percent and far more |
| pull of energy while it changes form | tens of percent |
| light as a source | 2 to 6 percent, early universe only; laboratory: nothing |
| pressure as a source | about 6 percent |
| heat as a source | about 4 percent at best, through the Moon model |
| motion of whole bodies as a source | about 1 to 2 percent in the general tables [M] |
| weak force energy | 1e-4 to 1e-3 |
| heat, being pulled | 4e-4 (Sun) to 1e-2 (MICROSCOPE); never weighed directly |
| own gravity, being pulled | 2e-5 |

In joules for the Earth, being pulled [O]: heat 1.8e31 J x 4e-4 = 7e27 J. Own gravity 2.5e32 J x 1.6e-4 = 4e28 J. Weak force 3e33 J x 1e-3 = 3e30 J. **So misses of 1e27 to 1e30 J inside the Earth would be unseen today.**

---

## 3. A fraction x that doesn't pull: when would we have noticed?
| Kind | Noticed as "pulled" from x = | Noticed as "pulling" from x = |
|---|---|---|
| nuclear binding | 1e-11 | 1e-10 (Moon model); 7e-2 (laboratory) |
| electric energy in nuclei | 4e-12 | 5e-11; 4e-2 (laboratory) |
| electron rest energy | 2e-10 | 4e-9 |
| electron motion | 3e-9 | 1e-7 |
| energy step in a clock atom | 3e-5 to 5e-5 | never |
| gravity's own energy | 2e-5 | 4e-5 [M] |
| heat | 4e-4 (Sun), 1e-2 (metals) | 4e-2 at best |
| weak force | about 3e-4 | about 1e-3 |
| radiation | 2e-5 (light) | 2e-2 to 6e-2 |
| pressure | - | 6e-2 |
| superposition | see clock atom | never |

Warning: "x of ALL energy" isn't in the table. It would be noticed at no x. Only an uneven x shows.

---

## 4. If the pull lags or jitters
I found no published table for this. The nearest is the literature on random pull, "Current experimental upper bounds on spacetime diffusion" (2403.08912, March 2024 [S]). It uses LISA Pathfinder, LIGO mirrors, nanowires and atoms, and it warns that the sharpest ones compare only two neighbours. A newer paper, 2605.05375 (May 2026), I know by title only. The rest is my own sum (`jitter_and_1000J.py`, `small_extras.py`). I tested the two rules used (noise strength = 4 x size^2 x memory time; heating) with random numbers. They hold to 6 and 3 percent.

**Jitter in being pulled, as a share per root hertz**
| Time scale | Reading | Limit |
|---|---|---|
| 10 ms | LIGO mirrors hanging in the Earth's pull (plumb lines not parallel) | about 2e-12 |
| about 30 s to 8 min | LISA Pathfinder: 1.74e-15 m/s^2 [M] / Sun's pull 6.05e-3 | **3e-13** |
| 5 to 18 min | MICROSCOPE, worked back from its error | about 5e-12 |
| 14 h | LISA Pathfinder, 6e-14 m/s^2 [M] | 1e-11 |

**Jitter of the Earth's or the Sun's whole pull**
| Time scale | Reading | Limit |
|---|---|---|
| seconds to minutes | superconducting gravimeters, 0.1 nGal [S, PMC6193024, 2018] | 1e-13 of g, for a steady tone |
| 5 h | same, 3 nGal [S] | 3e-12 of g |
| years | Moon ranging, 1 cm in 50 years | about 2e-14, for jitter with one year's memory |
| years | ranging to Mars | about 1e-13 for the Sun |
| drift | Sun, MESSENGER | 4e-14 per year [Q] |

**The big hole is fast jitter.** Quick jitter averages out. For a 2 kg cube (LISA Pathfinder) the allowed size grows as the memory gets shorter: 1e-13 at 1 s, 1e-10 at a microsecond, 3e-6 at 1e-15 s. **Below 1e-26 s even a jitter of 100 percent stays unseen.** If every atom jitters by itself, 100 percent is unseen by the cube already below 0.06 s.

**Heat closes part of that hole [O, rough].** If each particle's pull jitters by itself, matter warms by g^2 x size^2 x memory time per kilogram.
- Cold laboratory vessels (1e-11 W/kg [M]) and the Earth's heat flow (47 TW [M]): size^2 x time < 1e-13 s.
- White dwarfs: < about 3e-21 s.
- The coldest known neutron star (below 42000 K [M]): < about 1e-34 s.

A 100 percent jitter at the Planck time (5e-44 s) passes all of them. This fails if neighbours jitter together. I found no paper with exactly this sum. Similar sums exist for collapse models [M].

**Lag, two different things**
- *Pull points to where the energy WAS.* Very well excluded. In a small orbit run, such a lag changes the pace of an equal pair by 1.5 x n^2 x lag. For the double pulsar that gives **lag < about 2e-14 s**, though light needs 3 s across. [O, order of magnitude]
- *Pull has the wrong AMOUNT for a while after energy changed.* Hardly tested. A lag matters only where much energy leaves fast. The Sun loses only 7e-14 per year, so even a lag of a year is hidden. Black-hole mergers could test 10 ms, but at 5 percent missing mass the check is weak. No laboratory test found.

---

## 5. "A miss of some thousand joules for the whole Earth can't be seen by any means."
**Right for one case, wrong as a general sentence.**

**Where it is right, by a huge margin [O].** 1000 J is 1.1e-14 kg, or 1.9e-39 of the Earth. If the miss is steady, spread out, and shows only in the Earth's total pull:
- The Earth's pull is known to 2e-9 [M], or 1e33 J. The Earth's fall toward the Sun: 2.4e-14, or 1.3e28 J. That is 25 to 30 powers of ten short.
- The Earth takes in 1000 J of sunlight every 6e-15 s. No one could say what the "true" energy is to 1000 J.
- A freely falling body would be off by 9e-24 m after a year and 9 micrometres after a billion years. The quantum floor for a 1 kg body is passed only after some 3 million years. So it isn't forbidden in principle, only hopeless.

**Where it is wrong. Four questions decide:**
1. **How does the miss grow with size?** If it is a fixed amount per body, it is already excluded. A 1000 J miss on each test mass would make the two platinum masses (0.40 and 1.36 kg) differ by 2.0e-14. MICROSCOPE saw 0.0 +- 0.25e-14. That is nearly 8 sigma. **A fixed miss per body must stay below about 260 J.** Per atom: below about 4e-4 eV. If it grows with mass, surface, radius or the root of the mass, small bodies show nothing (shares of 1e-22 and less).
2. **Is the PULL missing or the ENERGY?** 1000 J of missing energy in one place is a schoolroom measurement: it warms a cup of water by 1 degree. As pull, 1000 J in one spot gives 7e-19 m/s^2 at 1 mm. The smallest source weighed so far holds 8e12 J, 8 billion times more.
3. **How often does it happen?** One miss hides. Real energy steps of +-1000 J at every Planck time would add up to 1e27 J in a day, about 0.2 degrees for the whole Earth. That would be seen. A steady 1000 J per second would not (the Earth gives off 47 TW).
4. **Does it break a rule?** In Einstein's theory, that energy equals the reading at the edge is what forbids extra kinds of waves and a preferred state of rest. If a small breach lets those in, one looks for them, not for the joules: wave loss of the double pulsar (1.3e-4), speed of gravitational waves (1e-15), self-push of pulsars (4e-20) [all M]. Whether 1000 J would do that depends on the model. The joule number alone doesn't say.

**Better sentence:** "A steady miss of a thousand joules that shows only in the Earth's total pull is out of reach by some 25 powers of ten. Its side effects, its growth with size and its repetition may not be."

---

## How sure I am
- Published limits marked [Q] or [S]: about 95 percent. The page reader shortens quotes, and I didn't check the numbers against the original pages.
- My x values for binding, electric energy and electrons: good to a factor of 2.
- Heat being pulled: factor of 3. Weak force: factor of 5.
- Jitter table: factor of 3 to 5. Heating of stars: one or two powers of ten.
- Question 5, the "right" half: very sure. The 260 J cap: sure within a factor of 2, if the miss is the same on both masses.

## What I did not find
- A published list of x per kind of energy with the final MICROSCOPE numbers.
- Any direct weighing of heat, of Casimir energy, or of anything in a superposition as a source.
- A laboratory number for pressure as a source. The papers I opened (gr-qc/0510041 and the abstract of gr-qc/0505040) are theory only.
- Results of the space clock ACES.
- A published limit on a lag in the AMOUNT of pull.
- I didn't re-read the general table of limits (Will, 1403.7377), so those numbers are from memory.
