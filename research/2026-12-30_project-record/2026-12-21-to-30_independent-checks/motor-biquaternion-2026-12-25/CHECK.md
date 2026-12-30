# The motor view, biquaternions and the power factor: the independent check, one settled list

25 December 2026, thread "Audit branch results independently". The check is the coordinator's pick, not Grant's. Texts: the result "One voxel port holds two motors" (Q2200 to Q2225), section 9ZA, framings 52, 60 and 66, as of branch head `c15b1d1f`. Two blind readers with own code (port/AUDIT.md, power/AUDIT.md), a full rerun (reruns/AUDIT.md), then for each reader a second one who tried to refute the first (challenge-port/, challenge-power/). Where they differ, this page follows the second. No person has checked this. Nothing on the branch was changed.

## What stands
- **The one equation (Q2213) is right with all its signs**, for the electron and for light, in both notations (1e-14 on 1,000 random sets each, two separate codes).
- **Grant's question has the right answer.** The offset is equal from both halves. Once the electron moves, one becomes twice as strong and the other half as strong at 0.6c. Their mean, 1.25, is the slowed clock.
- Speed over c is net power over stored energy times c, at every place on a line. The energy ledger from rest to 0.6c, the load angle, and the salient rotor on capacitors come back.
- Three rows are exact: Park as a turn, saliency as the tie, volts and amps as the pair of light's fields.
- Color and the weak force stay outside one biquaternion.
- All saved outputs come back byte for byte.

## What does not hold as written (settled)
| No. | Weight | Where | What the text says | What is true |
|---|---|---|---|---|
| M1 | high | title, section 1, framing 60, 9ZA | speed is an ideal transformer between what runs out and what runs in | The rule is right: out times n, in over n. A transformer does that to volts and amps and leaves net power alone. Here it is done to the two waves, and net power changes (0 to 383 keV from rest to 0.6c). A transformer of any ratio leaves a full standing wave standing. The right name is already in framing 60's "known before": Doppler shift, n being the square root of its factor |
| M2 | high | section 6, 9ZA, row 270 | one port's front-to-back ratio is the speed, one figure for any voxel | only for long waves that run straight along that port. For directions along no port the best port shows some 8 dB near light's speed. A voxel has to be graded by net flow over stored energy, summed over all its ports, in all directions. By the speed itself the 2.3 PeV electrons ask for 3.3e-32 m, not 5.7e-32 |
| M3 | medium | section 3, 6 | | the third phase delta has to be stated. All figures are for 90 degrees, the best case. There electron and positron run alike. At other values their speeds part in the first power of the spacing (at 1 radian and 3.5e-29 m by 1.7e-7, asked is 2.5e-20) and one port does not show it. At 0 and 180 degrees the voxel fails. Delta belongs in the list "put in" |
| M4 | medium | section 3 | the two motors at a port are separate lines | only if the wave runs along that port. Otherwise the sideways slope ties the forward half of one motor to the backward half of the other: 0.71 of the weight's own tie at 0.6c for a port at 70.5 degrees. A port model has to carry it |
| M5 | medium | section 1, 9ZA | the same equations, nothing left over on either side | right for the equations as written there, which are Dirac's equation with a motor's names. A real machine also has resistance, a rotor with an inertia and a law of its own, and no line along which waves run. The mean inductance does have a partner, a voltage common to both halves |
| M6 | medium | section 1, 2 | four rows exact, one wrong | three exact; slip only alike (first order in the speed); Clarke's zero part is a matter of writing, next row |
| M7 | medium | title, framing 60 row 5 | Clarke's zero part is the scalar only with four ports | with the three winding axes drawn as they lie in the machine it is the scalar for three phases too. It is nought only if the phases are put on i, j and k. Four is special because one sum and three directions use up all four numbers |
| M8 | medium | framing 60, 9ZA | the scalar part is the charge itself | for outward electric flux, yes. For four currents the sum is how fast the charge changes. For the electron's own wave it is the part in which both halves are in step. Its charge density is the sum of the squares of the two halves |
| M9 | medium | section 1, Q2203, framing 60 row 1 | Park's angle is the charge's phase; saliency exact with its angle | two angles under one name. A voltage turns both halves the same way, like the electrical time phase. The rotor's angle in the saliency turns them opposite ways and belongs to the weight |
| M10 | medium | framing 66, 9ZA | weight is reactive power on an AC line, exact | exact, but say which line. On an even cable vars swing between plus and minus along the line with mean nought. On a line whose impedance climbs by the same factor in every step, plain volts and amps read power factor v/c and the weight's share as vars at every tap. See below. On an electron nobody can put a probe |
| M11 | medium | section 2 | slip is speed, saliency is weight | each row is right by itself, not both in one machine. On the salient machine the rotor's speed over half the split of the two resonances is momentum over mc, not v/c |
| M12 | medium | living document, "a moving source or observer" | times n and over n for an electron and for light | for light's fields n squared: 12 dB front to back at 0.6c, against 6 dB for the electron |
| M13 | medium | framing 52 | the two fields hand the same energy back and forth | in an electron at rest both are equal and steady and hand nothing over on balance, as framing 66 and section 11 say. Title and table stand |
| M14 | medium | section 8, Q2216 | a push near 1.32e18 V/m makes the pair with chance exp(-pi E_c/E) | that is for a push that first brakes the wave and then drives it far the other way. From rest it is 6.4 per cent and not 4.3 at that field. The pair comes out of the vacuum, not out of the electron that is there |
| M15 | medium | section 5, Q2212 | a strong mix lowers speed and weight by one factor | in one direction. In three the weight falls three times as much as the speed. The electron also gets harder to push along a line |
| M16 | low | section 11, framing 66, 9ZA | one axis hands over all its strength | only at rest. At 0.6c it is 64 per cent, at any speed 1 - (v/c)^2. Framing 66 and 9ZA leave out that no axis can be picked out on one electron |
| M17 | low | heading in framing 60 | a drive already has the electron's sign | only one way of writing Park's turn has it. The page's text says so, the heading does not |
| M18 | low | Q2217 | gravity changes only the rates in front | if it stands still and is alike in all directions. A turning mass also turns the spin. No script tests the sentence |
| M19 | low | several | | "a lone half has no weight" is a typed constant and holds only if it carries charge. Back EMF is the electric half of the first-order boost. Decibels add only for speeds along one line. The j of a phasor and the I of the biquaternion are two different roots. "17 of 18 hold": only four of the 17 could have failed, which framing 60 does not say |

## The better bench picture for the power factor (found by the second reader, checked by this thread too)
Take a lossless line on which the wave speed is the same everywhere and the impedance climbs as exp(2 a x), as in an exponential horn. An ordinary volt and amp meter reads at **every** tap: power factor = v/c, vars over volt-amps = cut-off over frequency, that is weight over energy (0.6 and 0.8 at 0.6c; mine/taper.py, equations of the line solved directly). Below the cut-off no net power passes. One axis of the electron obeys exactly this line's equation. So in one direction weight does what a steady climb of impedance does.
- Whether the impedance climbs or falls only turns the sign of the vars; the power factor is the same.
- *Lead, by this thread, in one direction only:* if it climbs and falls by turns there is no cut-off and the line passes from the lowest rates. That is the balanced mix of plus and minus voxels as a bench part, and any lean to one side brings the cut-off back.
- It is a likeness. For the electron the impedance would have to climb 7.4-fold every 3.9e-13 m without end, and light sees 377 ohms on both sides. No support for voxels.

## Taken back from the first readers
"No lossless part can start a wave running": a coupler between two separate lines can. "Weight as vars is false for a real line": true of an even cable only. "The half-distance speed does not follow the floor": it does, at any delta. "V and I in one number only alike": exact as a pair. "Starting all voxels at one tick feeds two sets": a smooth start on both kinds of voxel feeds one, a start on one kind feeds both.

## If a port is to be stepped or built
State delta. Match light's half of the contact's speed to the electron's third by hand. Carry the sideways tie (M4). Fill both kinds of voxel with one smooth wave. Grade by all ports (M2).

## Not checked
The stepped block of 360,448 voxels and its energy books (framing 66, section 9ZB). The bias figures in framing 52. The dates of the old papers. The picture.
