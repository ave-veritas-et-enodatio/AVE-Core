# Independent check: one voxel port as a drive and as a biquaternion (Q2200-2206, 2208, 2209, 2211, 2213-2215, 2217)

Order kept: test note, own code (own/o1..o11, vox.py), own_verdict.md, then scripts, outputs, result, framings, section 9ZA.
own/o12.py was written after reading the result. The four saved scripts were rerun from copies in rerun/: 484 stored entries, none differs.

## Answer in short
The arithmetic is right. The one equation (Q2213) is right with all signs, for the electron and for light: 9e-15 on 1,000 random sets in my own code.
But it is Dirac's equation written twice. No equation of a real machine went into that comparison (ur_equation.py takes its "two motors" from Dirac's own halves).
What a machine really shares with it is one two-by-two table (saliency) and turns. The line that carries, d/dn, has no partner in a lumped motor. Two waves that run opposite
ways and are tied to each other are found on a bench in a Bragg grating or a coupled-mode line, not in a motor.
By the note's OWN rule (exact = "with no limit taken"; only alike = "the two agree only in a limit"), the five rows sent sort as:

| Row sent | Result says | By its own rule |
|---|---|---|
| Clarke zero = scalar = charge | wrong | "= charge" wrong (it is the rate of charge). "= scalar" is a choice: wrong with phases on i,j,k; exact with the windings' real directions |
| Park = rotation | exact | exact as a turn about one axis |
| fields that change strength = boost | exact | only alike: agrees to first order in v/c, and slip changes the rates seen, not the strengths |
| saliency = tie | exact | exact as a two-by-two table for the pair (forward, conjugate of backward); size put in |
| V and I together = E+iB in one number | exact as a pair | only alike as sent: same pair, but V+-ZI sorts by way of travel, E+-icB by hand |

So: two exact, two alike, one wrong or a matter of writing. Not "four exact".

## Faults
**F1 (high) "Speed is an ideal transformer between out and in" (title, In short, framing 60, 9ZA).** In the basis (out, in), n = 1.4142:
real transformer (volts x n, amps / n) = [[1.0607,.3536],[.3536,1.0607]]; boost = diag(1.4142,.7071).
The real part keeps out^2-in^2 (net power) and changes out x in. The boost keeps out x in and changes net power.
On a standing wave (electron at rest) the real part leaves P/S at 0; the boost makes it 0.6. On an electron at 0.3c the real part LOWERS P/S to 0.153; the boost gives 0.763.
1,000 random lossless two-ports: a standing wave stays standing, 3e-15. So no lossless part does it.
The sentence is true only if the transformer's "volts" are renamed the out wave and its "amps" the in wave. That is not the usual naming and the text never says it.
In volts and amps a boost is V' = 1.0607 V + .3536 ZI, ZI' = .3536 V + 1.0607 ZI: two dependent sources, a moving tap, not a part. The note's own rule "net power over stored energy is the speed" already rules a transformer out.

**F2 (high) "Clarke's zero part is the scalar only with four ports" (title).** Q2201's rule (sum = scalar; sum of number x port direction = vector) used on a motor's three winding axes,
120 degrees apart in a plane, gives scalar = 3 x Clarke zero, vector = 1.5 x (alpha, beta), rows at right angles, nothing over. Park is then a turn about k and leaves the scalar alone (2e-16).
Their own rows.json holds this row: ports 3, left_over 0, rows at right angles 2e-16. The "always nought" comes from putting the phases on i, j, k (a published way, arXiv 1601.01557), a different rule from the one used for four ports.
With 6, 8, 12 ports the sum is still the scalar. What is true: four is the only one of these numbers with room for a full space vector and nothing over (4 = 1+3).

**F3 (high) "The same equations term by term, with nothing left over on either side", "four are exact".** See the table. Left over on the machine: resistance, rotor inertia as a number of its own, no line.
Left over on the electron: d/dn, the second spin line, turns about the other two axes. Framing 52 names two of these itself.

**F4 (high) "One figure for any voxel" (section 6, 9ZA, row 270).** The arithmetic is right: 199.09 dB, 143.35 dB, 5.72e-32 m. The rule is not general:
- It needs the miss delta at 90 degrees. The text does not say so. In general in/out = (kd / 6 sin delta)^2.
- Even at 90 degrees the port ratio is not the speed at that level: port floor (kd)^2/36, but (1-v/c)/(1+v/c) from the group speed (= net power over stored energy) is (kd)^2/12. Factor 3, 4.8 dB; pitch 3.3e-32 m instead of 5.7e-32.
- For delta not 90 degrees the top speed is off in the FIRST power: 1-v/c = -(2/3) cot(delta) kd, opposite sign for the positron. At delta = 1 rad and 3.5e-29 m the port still shows 141.9 dB, but the speed is off by 1.7e-7 where 2.5e-20 is asked. The figure is blind to it.
- Travel must be along a port. Along x the best port shows (1+.577b)/(1-.577b) = 5.7 dB for any electron near light's speed.
- A plain lossless four-port net (one number per contact) carries its waves at 1/sqrt3 of the contact: best port 11.4 dB along a port, unbounded along x, at one and the same speed.
What holds for any long electron wave on this voxel: at port j, out/in = (1 + (v/c) cos)/(1 - (v/c) cos). For any net, only the sum over ALL ports, net flow over stored, is the speed (checked: equal to d omega/dk).

**F5 (medium) What the four-port sum is, for the electron's own wave.** Table row 2 and 9ZA call sum/differences the scalar/vector split, "not the same" as in step/out of step.
For the electron's wave it IS the in step/out of step split: A = (R+L)/2, B ~ (R-L)/2 (exact in my table), i.e. the imaginary and the real part of Phi. A is a whole quaternion.
"Nothing over" fails too: 16 real numbers come in, A and B take 8, the delta part takes 8. A resting electron with spin up is Phi = 0.707 I k: scalar part 0, charge 1.
Charge density = 2 x scalar of Phi Phi^dagger. The scalar of Phi turns with the charge's phase, so it can not be charge. Framing 60 "the scalar part is the charge itself" is wrong, and "with four ports, yes" is wrong for currents (their sum is again the rate).
By four numbers: outward flux of D -> charge; currents -> rate of charge; electron amplitudes -> in-step wave; |out|^2-|in|^2 -> minus the rate of change of its share there; |out|^2+|in|^2 -> its share.
"Common means rest, differential means motion" is right for an electron, not for a positron: at rest it is all differences.

**F6 (medium) Two different angles are both called Park's.** Saliency table needs the pair (i_f, i_b*). There the shaft turns the two OPPOSITE ways and the table's angle by 2 theta. In the electron that is the phase of the mass term (chiral angle).
The charge's phase turns both halves the SAME way and leaves the tie alone; in a drive that is the electrical time phase of the currents (checked: +a,+a against -a,+a). A turn in space about the port also acts alike on both halves of one spin line.
So "Park's angle, fed by a voltage: Exact" and "a drive has one shaft for this" (Q2203) do not fit "Saliency: exact, angle included". In the result's own line equation phi enters f and b with one sign (a carrier frequency), only cA_n with opposite signs (a shaft speed).

**F7 (medium) "A drive already has the electron's sign" (framing 60).** The minus belongs to writing a turn with half its angle and using it from both sides. Park's table is back after one turn (4e-16). The electron takes the half once, so there the sign can be measured. Section 9HA says it rightly: quaternions "do not explain their minus".

**F8 (medium) Framing 52's title: "the two fields of a single-phase motor".** A single-phase field goes through nought twice a cycle. An electron at rest does not pulse. Framing 66 and the result's section 11 say so: one axis is single-phase, the whole is like a balanced machine. Framing 52 is not corrected and does not list it under "where it stops".

**F9 (medium) Gravity "changes the rates in front ... and not the signal" (Q2217, "Holds, identity").** Right for a static field that is alike in all directions. A turning mass or a gravitational wave also turns the local frame, and that acts from the left on Phi (six numbers, three turns and three boosts). No script tests this sentence.

**F10 (medium) The voxel law's conditions are not stated.** delta is given no value, though the speed's first-order error, the difference between electron and positron and the 1.4 per cent miss at delta = 45 and 135 degrees all come from it (levels shift by cot(delta) k^2/9). Even at 90 degrees the top speed is (1 - mu)/3.
"One electron and no twin" drops the correction already in 9HA: a second full set lies half a turn a hop higher at every k (levels come as lambda and -lambda, 2e-15). delta = 0 or 180 degrees puts flat levels on the electron.

**F11 (low)** "Of all changes that keep the strength" (Q2203): seven were tried; of all 28 real ones 16 pass the tie; it is one only if turns and boosts are asked for. ur_rows.py prints one variable twice as "leave turns and boosts alone" and "keep the strength" (mine: 8 and 4). "A lone half has no weight" holds for a charged half; one tied to its own conjugate has weight (Majorana). The four-port table has determinant -1 in the note's port order: a turn and a mirror. "Back EMF is the first-order part of the same boost": it is the E half; the B half is 3e-14 of B at 50 m/s.

## Lines: verdict, and could it have failed?
Q2200 arithmetic holds, "wrong" not forced; no. Q2201 holds for plain numbers; no. Q2202 holds; no. Q2203 holds for one-sided changes, last sentence wrong; no.
Q2204 numbers hold, transformer clause only under renaming; no. Q2205 holds as arithmetic; no. Q2206 holds; no. Q2208 holds; no. Q2209 holds for a charged electron; no.
Q2211 holds for Phi; "two splits not the same" fails for the electron's four-port sum; no. Q2213 holds; only a sign. Q2214 fails at the port as they say (18 % at 0.99c); yes. Q2215 holds; hardly (lines known by head). Q2217 holds for color and the weak force, gravity too wide; no.

## Verified directly
Everything with a number above. Whole-zone scan 40^3 for 7 useful values of delta: no further wave at the electron's level except at 0 and 180 degrees (.3,.5,1,90 deg,-90 deg,2,2.6 clean).
Light's angle on contacts with own code: levels in a steady field B follow Dirac's to 3.4 per cent or better at these wave lengths (the saved script tests only an even potential, which is a shift).
Q2215: slope 4/3 of the hop rate, further waves at exactly the level on the line, fraction of zone below e goes as e^2 (so lines).
## Inferred only
Reluctance-torque row (by hand: same product, Im of e^{2j theta} i_f* i_b*). Weak force. Gravity (standard spin connection). Statistics: nothing in the equation, which is for plain numbers.
## Not checked
Q2207, Q2210, Q2212, Q2216, sections 8 and 11 of the result, the picture. The 2.3 PeV electron energy: the abstract of arXiv 2204.02956 gives 1.1 PeV light and no electron energy. Dates of the old papers: the abstract of hep-ph/0112317 confirms Lanczos's quaternion form but gives no year.
