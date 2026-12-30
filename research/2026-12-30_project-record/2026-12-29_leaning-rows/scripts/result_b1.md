
## The picture
Think of a street grid where each street is a little faster one way than the other. A black hole is a neighborhood where every street runs inward, whichever way you want to go. Inside it the streets get so short of room that a car can no longer tell which street it came by. It isn't locked in. It just never finds the few streets that lead out.

## Bill 1. What makes a link lean?
### What can be read of a lean
Only its sum round a closed loop: how much longer a signal takes one way round than the other. A lean whose loop sums are all nought is a matter of how the parts' clocks are set, for waves long against a part (local statement, checked by hand).

### The rule: whatever gives way leans against the motion
1. A lean v gives a wave with momentum p the extra energy v x p. That's what leaning means.
2. So a maker that is free to settle has the energy E(maker) + sum of v x p. For given momenta it takes the lowest level. A lowest level of something that is linear in p can only bend down as p grows. Bending down means: more momentum along x gives a lean more *against* x.

This holds for every maker in its lowest state, or kept at a fixed heat, whatever it's made of. I tried it on 200 random makers with 24 levels and three links, and on 100 more kept at a heat: none leaned with the motion (`s1_sign.py`, `s1b_more.py`). A maker held at its *top* level always leans with it.

What's measured is *with*. Gravity Probe B saw 37.2 +- 7.2 thousandths of an arcsecond a year where 39.2 are due ([1105.3456](https://arxiv.org/abs/1105.3456), from the project's notes). The laser satellites see the same way of turning, by now to 1 or 2 parts in a thousand ([LARES-2, Nature 2026](https://iris.uniroma1.it/handle/11573/1771060), [Physics World](https://physicsworld.com/a/frame-dragging-measurement-around-the-earth-sets-new-precision-record/)).

### The makers, sorted
| Maker | In the lab or on paper | Leans | Pays | Verdict |
|---|---|---|---|---|
| **Gives way**: springs, compasses, ferrites, crystals with frozen arrows, a second fluid between the rows that gets pushed | Lab. Light runs differently one way and the other through such crystals, by 1 part in 100,000 to 1 in 100 ([1211.0530](https://arxiv.org/pdf/1211.0530)). A drifting electron gas drags waves by up to 3.6 percent ([graphene, 2021](https://www.nature.com/articles/s41586-021-03574-4)) | **against** | nobody, it's a fall to a lower level | out, by sign |
| **Held at a top**: a maker with energy below nothing | Paper only | with | nobody has to: empty space would pour itself out as light | out, unless its waves end below 3 MeV ([hep-ph/0311312](https://arxiv.org/abs/hep-ph/0311312v2)) |
| **Driven**: rows pumped in step by a running wave, the phased array's trick | Lab for light in a medium that itself doesn't move ([PMC6911182](https://pmc.ncbi.nlm.nih.gov/articles/PMC6911182)) | either way, as the phases are set | the pump, all the time | possible, but every phase near every mass is set by hand |
| **Takes momentum in**: the mass's momentum goes into the maker and spreads in lines, like charge on a net of capacitors or a load in a truss | Paper only, on still rows without light or matter ([gr-qc/0606100](https://arxiv.org/pdf/gr-qc/0606100), [1003.0009](https://arxiv.org/pdf/1003.0009), [1702.07613](https://arxiv.org/pdf/1702.07613)) | **with** | whoever sets the mass moving | **the one left** |

Why the last one gets round the rule: it isn't free to settle. As with a capacitor, the charge is given, and the voltage has to follow. Here the momentum is the charge and the lean is the voltage. A push drives a compass. It *fills* a capacitor.

Electricity does it the other way round. There charge is taken in, and currents give way, so parallel currents attract. In gravity mass gives way and momentum is taken in, so "parallel currents attract in electricity but repel in gravity" ([Lynden-Bell and Katz](https://web3.arxiv.org/pdf/1312.6043)).

### The law of the one that's left
The lean round a moving mass is (G/2c^2 r) x (7 P + n (n.P)), with n the direction from the mass. That's Einstein's measured law ([gr-qc/0312082](https://arxiv.org/pdf/gr-qc/0312082), Eq. 2.38). It's also, term for term, Kelvin's formula of 1848 for a point load in a stiff solid, if that solid resists shear and doesn't resist even squeezing (Poisson's ratio -1). I checked the match with numbers and on a grid of 64^3 parts (`s1_sign.py`).

| | Value | Comes from |
|---|---|---|
| Stiffness against shear | c^2/(16 pi G) = 2.68 x 10^25 kg/m | gravity's strength, put in |
| What a lean of just one stores in one part 1e-31 m wide (half the stiffness x s x c^2) | 1.2 x 10^11 J, as heavy as 1.3 x 10^-6 kg | follows from the line above |
| Lean ahead of the mass to lean beside it | 8 to 7 | the choice "no resistance to even squeezing", put in |
| Part of it that a loop can read | 4G/c^2 for each unit of momentum, the same for *every* such solid | comes out |
| Lean at the equator from the Earth's turning | 2.1 x 10^-7 m/s, 7 x 10^-16 of c | |
| Lean at the ground from the Earth's 370 km/s through the sky's glow | 3.4 x 10^-12 of c | |

**It has to match the slowing to 1.6 parts in a billion.** Otherwise the state of rest shows in the way lone pulsars spin (by hand from [1307.2552](https://web3.arxiv.org/abs/1307.2552)). My spec from before the reading had 1 part in 100,000, which was too mild. So lean and slowing can't come from two separate parts of the design. They have to be one law.

**Its own waves have to be gravity's waves.** The maker is the rows' stretch in motion. In print, still rows with such a maker have waves whose pace hangs on the beat ("a local theory leading to z = 1 gravitons at long distances is still unavailable", [1003.0009](https://arxiv.org/pdf/1003.0009)). In 2017 gravity's waves and light came in together, to about 1 part in 10^15 ([1710.05834](https://arxiv.org/abs/1710.05834v2)). So the makers in print are out as they stand, the sort isn't.

**Past one it has to be held up.** A link that leans by itself has a floor to its energy only below one: at 1.5 the lowest share is -0.5 of the link's own. The maker that takes momentum in can hold it, because its lines carry the load.
