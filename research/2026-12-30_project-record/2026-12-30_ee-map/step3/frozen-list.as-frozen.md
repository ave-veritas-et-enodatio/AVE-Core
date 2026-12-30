# Step 3, fewer settings: frozen before any sum

Written 2026-12-30, 18:28Z (the exact time is in frozen-list.sha256), by the thread "Map known physics onto electrical engineering". Grant's go-ahead: card tap "Yes, step 3", 18:03Z. No sum of step 3 had been run when this was written.

## 0. What I already knew, so nobody takes this for blind
From the first pass this afternoon (`../scripts/fewer_settings.py`, `koide_decoy.py`):
- the ring: ratio 0.666664 +- 0.000005, tau 1776.969 against 1776.93 +- 0.09; quarks 0.849 (up) and 0.731 (down); luck 1.35e-5 for one formula fixed beforehand, 4.6e-4 if it may pick from 32 fractions, 37 % if 1,000 such formulas were tried;
- neutrinos: 0.0004 eV and 0.059 eV with one sign turned over;
- first quark angle: 0.2188 against 0.2243, 2.8 uncertainties off with last year's strange weight;
- first neutrino angle: 0.3182 against 0.3036 +- 0.0064, 2.3 uncertainties off.
Worked out in my head since, while reading: most of the answers to R1 to R10 below (each says what I expect), and that this year's strange weight (92.9) with the tables' 90 % ranges turned into one uncertainty moves candidate 3 to between 3 and 5 uncertainties.
NOT known to me: how often other triples and other formulas do as well (section 4), the size of light's load on the ring in MeV of tau, whether a running wave on a real net of lines keeps the half and half once the wave gets short, and what candidate 4 says about the neutrinos' one-way turn against today's fit.

## 1. The list, word for word as on the plan page. Nothing gets added
| # | Relation | Whose | Would save | TOLD to it | LEFT TO MISS |
|---|---|---|---|---|---|
| 1 | Ring of three alike coils, coupled at half power, one-way twist: (sum of weights) / (sum of their roots)^2 = 2/3 | Koide 1981/82 | the tau's weight | electron's and muon's weights; the half and half (a fraction, by hand) | the tau's weight. The twist is NOT saved, it's what the muon over the electron says |
| 2 | The same ring for the neutrinos with one root turned over | Brannen, by way of Koide | the lightest neutrino's weight | the two measured spacings, the half and half, which root is turned, the order | the lightest one, and nobody has measured it. It can't fail today |
| 3 | Two coils, one with no spring of its own: tangent of the angle = root of (down / strange) | Gatto, Sartori, Tonin 1968 | the first quark angle | down's and strange's weights, the missing spring | the first quark angle |
| 4 | One of the three neutrino modes is Clarke's alpha mode: shares 2/3, 1/6, 1/6 | "TM1" in print | the first neutrino angle | the third angle | the first angle. SECOND STATEMENT, same relation: the muon's share of that mode is 1/6, so with the second angle told, the one-way turn is left to miss |
| 5 | The smallest one-way loop has three ports, so three families | Kobayashi, Maskawa 1973, in circuit words | nothing: a fact to explain | - | - |

Found AFTER the list was written, so they DON'T COUNT, whatever they give:
- Alikhanov (arXiv 2601.18781, Jan 2026): the roots of the two neutrino spacings, sum over difference = root of 2. I saw today, while collecting readings and just before writing this, that it sits on the newest readings. It isn't on the list. Noted for step 5.
- Rivero (arXiv 2606.10060, June 2026): the ring turned inside out for the down quarks. Used only as a counter-case below.
- The twist 2/9 (Brannen): not on the list; the muon's weight rules it out as it stands.

## 2. Readings, all from this year's tables unless named
electron 0.51099895069(16), muon 105.6583755(23), tau 1776.93(9) MeV (PDG 2026).
up 2.16(7), down 4.70(7), strange 92.9(7) MeV at 2 GeV; charm 1272.9(4.5), bottom 4186(6) MeV at their own rate: PDG 2026, printed at 90 %, so one uncertainty = printed / 1.645. top 172.60(27) GeV. strange over the mean of up and down 27.33 (+0.18 -0.14), up over down 0.462(20), both 90 %.
All quarks read at one common rate (that of the Z): Xing, Zhang and others as in hep-ph/0602134 or newer; only used for "does the ring hold there".
|V_us| 0.22431(85) (average PDG 2026), |V_cb| 0.0407(13), |V_ub| 0.00389(16), |V_td/V_ts| 0.207(3); one-way turn of the quarks 1.154(25).
Neutrinos: sin2 th12 0.3036(64) and spacing 7.388(78)e-5 eV2 (JUNO, arXiv 2609.37895); sin2 th13 0.02248(57), sin2 th23 0.470 (+17 -14 in the last digits; second low point near 0.56), turn 212 (+26 -36) degrees, spacing 2.511(21)e-3 eV2 (NuFIT 6.1).
CHANGE AGAINST THE PLAN PAGE: strange 93.5(8) was last year's. I use 92.9(7) and show both.

## 3. The lines
- FAILS (Grant's plan, unchanged): it misses a measured number by more than FIVE uncertainties, or it needs as many settings as it saves. Uncertainty = one sigma, the told numbers' and the measured one's together.
- For candidate 3 the verdict uses the two weights as in the tables (as on the plan page); the road over the two ratios is shown beside it, whatever it says.
- For candidate 4 the verdict uses JUNO's own 0.3036(64). The second statement is judged on its own, with the same five.
- BETWEEN two and five uncertainties: neither in nor out. A lead.
- SAVES A SETTING, in my words (stricter than the plan): within two uncertainties, AND luck under 1 in 100 with all formulas of its kind counted, AND a reason. Whether a relation without a reason counts as saved is Grant's call, not mine.
- Five uncertainties is a wide line. What a wrong rule gives (section 4) goes next to every verdict.

## 4. The luck tests, and how many formulas I count as tried
A. RING, dice: three weights thrown evenly on a log scale from 0.1 MeV to 10 GeV; how often the ratio lands as close to 2/3 (closeness = the larger of distance and uncertainty). I count 1,000 formulas of this kind and size as tried, each allowed 32 simple fractions (denominators up to 12, from 1/3 to 1). Already run: 37 %.
B. RING, a real count in place of the guessed 1,000: ALL formulas (sum of m^p)^(1/p) / (sum of m^q)^(1/q) and its q-th and p-th powers, with p and q from 1/4, 1/3, 1/2, 2/3, 3/4, 1, 3/2, 2, 3, 4, with plus signs or one root turned over, against all fractions with denominators up to 12 between 0 and 1. How many hits as close as the ring's do the real three weights give, and how many do dice give on average?
C. RING, its own rule on others: all 20 triples of quarks, four sign choices each, once at the tables' own rates and once at one common rate; how many land within 1 % of 2/3, and how many do dice give?
D. RING, history: it was on paper in 1981/82, when the tau read 1784 +- 4 (or 1784.2 +- 3.2). The reading moved in 1992. Chance that a wrong rule lands within 0.09 MeV of today's reading, if the wrong rules on paper then were spread evenly within 10 MeV of the old reading. I count 10 such rules as tried; I can name two, Koide's (1777) and Barut's of 1979 (electron x (1 + 3/2 x 137 x sum of n^4): some 1786), which fitted the old reading better.
E. CANDIDATE 3: 3 quark angles x 6 weight ratios (d/s, s/b, d/b, u/c, c/t, u/t) x 6 powers (1/4, 1/3, 1/2, 2/3, 1, 3/2) x (sine or tangent) = 216. How many land as close as candidate 3 does (in per cent), for the real weights and for dice?
F. CANDIDATE 4: eight patterns in print count as tried, somewhere between 0.25 and 0.5. Chance that one of eight lands as close (in uncertainties).
G. CANDIDATE 2: none needed, nothing is measured.

## 5. Circuits I'll ask for a reason
A reason COUNTS only if (i) it gives the relation without a knob that was turned to it and without "equal shares" typed in, AND (ii) it says at least one other thing that can be checked. I went looking for circuits that give 2/3, so finding one proves nothing by itself; the other thing it says is the test. Caution: 1/root 2 is electrical engineering's commonest number.
| # | Circuit | What I expect |
|---|---|---|
| R1 | a long wave running on a net whose junctions have three alike lines; weight = power leaving on each line | 2/3 at every direction, because the electric and magnetic halves of a running wave are equal; 2/N for N balanced lines. Other things it says: three partners from the arriving powers; four lines if all directions of space are to be alike |
| R2 | three coils that saturate each by itself | a dial, or 7/9 |
| R3 | the most power through a choke (an arc furnace at power factor 0.707): energy ~ common x twisted. Koide's own potential | 2/3, but equal self terms are typed in |
| R4 | coupling at its passive limit | 1/2 |
| R5 | a ring that builds itself, steps pulled by their own traffic | 1, 1/2 or 1/3 |
| R6 | on/off inverter at half duty | 0.6, or 1 and 1/2 |
| R7 | fed by noise | 1/2 or 0.39 |
| R8 | one phase driven, the others at rest | 1 |
| R9 | the flattest three-coil filter | 5/9 |
| R10 | a half-turn line used twice (Shulga, arXiv 2605.10245): two counts, each shared evenly between the two senses round the ring | 1/2 if simply squared, 2/3 if the counts are counted |
A circuit I think of later is marked as such.
NOT run: a wave on the project's own voxel net. That would be a try, and tries are on hold.

For 3: a reason is a mutual or a spring that geometry makes nought. For 4: a symmetry that pins the alpha mode. For 5: Kirchhoff's count of meshes.

## 6. Light's load
A rule set at the grain and loaded by light afterwards is not the rule we read. I work out how far that moves the tau, for the ring; whether it touches candidates 3 and 4; and what would cancel it (Sumino's bucking coil).

## 7. Counter-cases to try before I say "can't"
a. "The quarks don't obey the ring": other signs, other triples, turned inside out, another common rate.
b. "Light's load spoils any reason at the grain": an equal load on all three; a rule about energies at rest, which come loaded.
c. "Nothing sets the twist": a circuit that picks its own twist.
d. "Candidate 2 can't be tested": what reading would.
e. "Three ports, so three families": four and five ports; one-way without a loop; families not tied to ports.

## 8. Books, for every result
Energy in, stored, out, and who pays for a gap. How many settings go in and out. What is taken for granted, what is borrowed from known physics. Rung: consistency, compression or prediction. No try is spent: published relations against published readings, nothing worked out from a voxel's parts.
