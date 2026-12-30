# Step 2: the clean decays, frozen before any sum

Written 2026-12-30, 17:26Z, by the thread "Map known physics onto electrical engineering", before a single sum of step 2 was run.
WHAT I ALREADY KNEW: the first pass (`../scripts/one_leak_filter.py`) had the tau, neutron, pion and kaon within 5 %, hyperons 8 to 16 % low, charm and bottom rough. And I know from print that the kaon's two readings of the first quark angle don't agree. They stay on the list, because the rule below picks by known corrections and not by outcome.

## The rule
1. Nothing that goes into a sum comes from the decay it is held against.
2. CLEAN: the predicted rate is known to better than 1 % (one uncertainty, inputs and corrections together).
3. SHARP: the measured rate is known to better than 1 %, too. Only clean and sharp decays can fail step 2.
4. BLUNT: clean on paper, but measured worse than 1 %. Shown with its distance in uncertainties, can't fail the step.
5. ROUGH: the sum itself is worse than 1 %. Shown, and what makes it rough is named.
6. FAIL LINE, by the letter of the plan: a clean and sharp decay misses by more than 1 % with its known corrections in. The distance in uncertainties goes next to it, but doesn't soften it.
7. Lattice sums (color's own line, worked out on a grid): FLAG 2024, averages with four quarks in the sea. One source for all, so I can't pick.
8. Nothing gets added to or taken off the list after the first sum. A slip in a formula is put right in the open, with both numbers shown.

## Settings told to the circuit (from the 26)
Light's strength 1/137; the weights of electron, muon, tau, W, Z, top, Higgs and the quarks; the bias 174.1 GeV, from the muon's life; one first quark angle, from the ratio of kaon to pion going to muon and neutrino (K_mu2 over pi_mu2, the reading with the smallest total uncertainty); the two small quark angles from PDG 2026; color's strength 0.118. A splitter with three outputs that loses nothing: the squared shares of each quark line add up to 1.
Told besides, because color makes them: weights of pion, kaon, neutron and proton, the neutron's 1.2756 (its own spin measurement), f+(0) and f_K/f_pi from FLAG.

## Clean and sharp: these can fail it
| # | Decay | Corrections that go in, and where they come from |
|---|---|---|
| 1 | tau to electron and two neutrinos | final weight, light's load (alpha/2pi x (25/4 - pi^2)), corner factor 1 + 3/5 (m/MW)^2 - 2 (ml/MW)^2 (arXiv 1307.6900) |
| 2 | tau to muon and two neutrinos | the same |
| 3 | pion to electron over pion to muon | light's load, two loops of the pion: (1.2352 +- 0.0001)e-4 (arXiv 0707.3439) |
| 4 | kaon to electron over kaon to muon | the same source: (2.477 +- 0.001)e-5 |
| 5 | tau to pion over pion to muon | (0.18 +- 0.57) % (arXiv 2107.04603) |
| 6 | neutron | 5099.33 s, inner load 0.03983(27) (PDG 2026, eq. 67.5) |
| 7 | nuclei that go 0+ to 0+: is it one constant? | Hardy and Towner's own list (arXiv 1411.5987), with and without their two nuclear corrections |
| 8 | charged pion to neutral pion | recoil, electron weight, light's load 0.0332(3) (arXiv 2003.09798; hep-ex/0312030) |
| 9 | kaon to pion, electron or muon, neutrino: five measured rates | f+(0) = 0.9698(17), PDG 2026 table 67.1 |
| 10 | W: share of one lepton door | nine loads, six of them with color's correction to third order |
| 11 | Z to a pair of charged leptons | the two grips from the measured mixing, one loop number (LEP, hep-ex/0509008) |
| 12 | the muon's electron: how its energies are spread (rho), how it turns (delta, xi) | 3/4, 3/4, 1: a left half on both sides. Light's loads are taken out by the experiments |
| 13 | a muon that moves: its life at 29.3 times its rest energy | none: life at rest times apparent over reactive |
| 14 | positronium, the only one that leaks into light's line alone: two or three counts | first loads, published to third order |

## Clean but blunt
15 tau to kaon over kaon to muon; 16 W's whole width; 17 top quark; 18 strange charmed meson to muon and to tau (f_Ds from FLAG); 19 Higgs to two taus and to two bottom quarks.

## Rough, and why
20 neutral pion to two counts of light (color's own loads, 1.4 %); 21 hyperons; 22 charm and bottom going to an electron (a quark's weight to the fifth power); 23 rare: two muons from a strange bottom meson.

## What each one falls into
For every particle on the list: main doors and shares, energy in and out, Q, and the rule that shuts the other doors.

## Opposites I will try before saying "can't"
a. "The shares have to add up to 1": let a fourth output take some.
b. "The weak line touches left halves only": let it leak to right halves, and see what the kaons ask for.
c. "The neutron has no other door": let a hidden one take what the beam and the bottle disagree on.
d. "A circuit can't say when one muon goes": look for a circuit that goes all at once at a random moment.
e. "The fifth power needs the filter": what other circuit gives the same slope?
