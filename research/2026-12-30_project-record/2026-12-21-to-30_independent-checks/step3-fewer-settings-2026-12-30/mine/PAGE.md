
# Step 3: fewer settings

2026-12-30 · step 3 of 6

**No setting is saved yet, so the 26 numbers stay 26.** The ring of three comes closest. Tell it the electron, the muon and one plain half, and it gives the tau’s weight to 22 parts in a million, inside the reading’s own 51. But the half is typed in by hand, and I count it as a setting until a circuit gives it a reason. So the ring costs one and saves one. I asked ten circuits for a reason, and none gives one that holds anywhere else. The two angle rules are 3.6 and 2.3 uncertainties off, neither in nor out.

That count is your call. If a plain half isn’t a setting for you, the ring saves one and 26 becomes 25.

[FIGURE: The ring of three, once as coils and once as phases. Roots in √MeV · worked out in ee-map/step3/ring.py]

## The five, against the readings

| Relation

 | It’s told

 | It gives

 | Read

 | Off by, in uncertainties

 | How often dice do as well

 | 
| **Ring of three** (Koide, 1982)

 | Electron, muon, the half, weights at rest

 | Tau 1,776.969 MeV

 | 1,776.93 ± 0.09 [https://pdg.lbl.gov/2026/tables/rpp2026-sum-leptons.pdf]

 | 0.4

 | 39 % by the count I froze, 5 to 9 % without the trivial hits

 | 
| **The same ring for neutrinos**, one root turned over (Brannen)

 | Two spacings, the half, the turned root, the order

 | Lightest one 0.0004 eV

 | Nobody can yet

 | It can’t fail today

 | It finds one for almost any two spacings

 | 
| **Two coils, one without a spring** (Gatto, Sartori, Tonin, 1968)

 | Down and strange

 | First quark angle, sine 0.2194 ± 0.0011

 | 0.2243 ± 0.000 [https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf]9 [https://pdg.lbl.gov/2026/reviews/rpp2026-rev-ckm-matrix.pdf]

 | 3.6

 | 58 %, among 216 formulas

 | 
| **Clarke’s alpha mode** for one neutrino mode

 | Third neutrino angle

 | First neutrino angle, 0.3180

 | 0.3036 ± 0.0064 [https://arxiv.org/abs/2609.37895]

 | 2.3

 | 62 %, among 8 patterns

 | 
| **The smallest one-way loop has three ports**

 | Nothing

 | At least three families

 | Three

 | It’s a fact

 | It saves nothing

 | 
The plan’s fail line has two halves. No relation misses its reading by more than five uncertainties, but that’s a wide line, so the last column counts as much. The other half is “needs as many settings as it saves”, and by my count the ring does. So it fails there.

## The ring in circuit words

- **Three balanced phases ride on a DC level.** Read them at one instant, 12.73° in, and you have the roots of the three weights. A root goes with a weight the way an amplitude goes with a power.
- **The rule is that the DC equals the AC’s RMS.** So half of the 1,883.1 MeV is common and half is twisted, to 15 parts in a million. That’s a power factor of 0.7071, 45° [https://arxiv.org/abs/hep-ph/9402242] on the power triangle.
- **As a ring, it takes a one-way tie.** In step the three coils make the tau. The two ways round make the muon and the electron, and without the one-way twist those two would weigh the same.
- **It holds for weights at rest only, with light’s load in them.** Read all three at one common rate and it misses by 0.2 % [https://arxiv.org/abs/hep-ph/0602134], 225 to 261 uncertainties. Set the ring at a voxel, and light’s load afterwards puts the tau 23 MeV too low. So if the ring is real, either the whole pattern sets the weight and no voxel does, or something takes out 99 % of light’s load, as Sumino [https://arxiv.org/abs/0812.2103] proposed.
- **The quarks don’t follow it.** At one common rate [https://arxiv.org/abs/1112.3112] the down kinds miss by 11 % and the up kinds by 33 %.

## Could it be luck?

I let a script try 504 formulas of the ring’s kind against 46 simple fractions. **Two fit the three weights this closely. One is the ring, and the other is nonsense:** third powers over three-quarter powers come to 6/7, and that gives the tau 1,776.958 MeV. Dice land such a hit in 39 % of all throws by the count I froze. Most of those are trivial, because one weight dwarfs the other two. Without them it’s 5 to 9 %. In yes-or-no questions, knowing the tau this well is worth 16, and picking the ring out of that family costs 14.5.

Its history speaks for it. The ring was on paper in 1982, when the tau read 1,784 ± 4 MeV, and the reading moved onto it in 1992 [https://arxiv.org/abs/hep-ph/0506247]. Barut’s rule [https://arxiv.org/abs/hep-ph/0505220] of 1979 fitted the old reading better and is 102 uncertainties off now. With ten such rules on paper, one of them gets that lucky 1 time in 12.

## Ten circuits, asked for the half

| Circuit

 | It gives

 | What else it says

 | How that stands

 | 
| A wave on a net with three alike lines at every junction. A weight is the power leaving on one line

 | 2/3 for any long wave, because half of a running wave is electric and half magnetic

 | The weights change with the direction of travel. One degree more, and the electron weighs 0.16 MeV

 | Wrong in plain space. It would take an inner net

 | 
| The most power through a choke, like an arc furnace at power factor 0.707. Koide’s own recipe [https://arxiv.org/abs/hep-ph/0506247] comes to the same

 | 2/3

 | Nothing. Its two self terms have to be alike to 2 parts in 100,000

 | One number typed in for another

 | 
| A half-turn line used twice [https://arxiv.org/abs/2605.10245]

 | 2/3 if you count counts, 1/2 if you square the wave

 | The same rule for the quarks

 | They miss it

 | 
| Seven more: saturating coils, the passive limit, a ring that builds itself, an on/off inverter, noise, one phase driven, the flattest filter

 | Anything but 2/3

 |  |  | 
I went looking for 2/3, so finding it says little. Ten circuits that land on one of eight simple fractions hit it 3 times in 4.

## The two angles

**Quarks.** Tie two coils, one with no spring of its own, and the tangent of their mix is the root of down over strange. On the plan page that was 2.8 uncertainties off, because I had taken the tables’ 90 % ranges for one uncertainty. Put right, and with this year’s strange weight [https://pdg.lbl.gov/2026/tables/rpp2026-sum-quarks.pdf], it’s 3.6, or 4.7 over the ratio of the two. Kaons read that angle two ways (step 2): against the muon door alone it’s 4.9, against the pion door alone 3.3. The same rule misses the next pair by a factor of 3.5. A missing spring among the up quarks, too, would mend the first angle at the price of one setting. Then two other readings miss by 6 and 7 uncertainties.

**Neutrinos.** If the three neutrino lines look the same after a junction and a swap of the muon’s and the tau’s line, one mode is Clarke’s alpha mode, and the first angle follows from the third. JUNO aims for [https://arxiv.org/abs/2204.13249] ± 0.0015 in six years, and then it stands or falls. It also asks for a one-way turn of 75, 98, 263 or 285 degrees. All four are within 3.8 uncertainties of today’s 212, so that part can’t fail yet.

## Why three

**A box with two ports that loses nothing can’t be one-way. With three ports it can, and that’s a circulator.** Tie N coils all to all, and Kirchhoff counts (N − 1)(N − 2)/2 meshes. That’s also Kobayashi and Maskawa’s count of one-way twists that can’t be undone. Three is the first N that has one. So a world with a one-way twist needs at least three families. Why there’s no fourth is a reading, 2.9963 ± 0.0074 [https://arxiv.org/abs/1912.02067], and no circuit of mine says it.

## What a material would have to do for the ring

- Hold three alike parts in a loop at every place, and tie them one way, as a biased ferrite or a flywheel does.
- Keep the tie at −3.01 dB to 15 parts in a million, and the twist at 12.73° a tie. One degree more, and the electron weighs 0.16 MeV.
- Do it with light’s load on, or cancel that load to 99 %.
- Leave the quarks out of it.

## Energy books

| Case

 | In

 | Stored

 | Out

 | 
| One of each

 | 1,883.1 MeV, paid by whatever makes them

 | 941.55 MeV in the common part, 941.55 in the twisted part

 | The muon’s and the tau’s when they go. The electron keeps its own

 | 
| Somebody turns the twist

 | Nothing

 | The sum stays 1,883.1 MeV and moves among the three

 | Nothing

 | 
The second row is a problem, too. Turning the twist costs nothing, so nothing in the ring holds it at 12.73°.

## What this rests on

- **Taken for granted:** weights at rest, three coils exactly alike, roots that add, no loss, small signal. The ring is lumped, and nobody says where it sits. It holds for finished weights only, so I read it as bulk and emergent.
- **Borrowed:** all five relations, every reading, and light’s load to first order. A saved setting would be compression. As it stands, all of it is consistency.
- **The opposite, tried:** “The quarks can’t follow the ring” gave way halfway. Turned inside out [https://arxiv.org/abs/2606.10060], it fits the down kinds to 1.6 uncertainties, but a search found that in June, so it doesn’t count here. “Light’s load spoils any rule set at a voxel” holds, unless the load is alike on all three or bucked out. “Nothing sets the twist” holds for the rings I tried: with one term they rest where two of the three weigh the same, and with two terms it’s a dial again. The published 2/9 of a radian misses the muon by 452 uncertainties. “The neutrino ring can’t be tested” holds for every reading now planned, since it takes a sum good to 0.0002 eV.
- **Found later, so left out:** Alikhanov’s rule [https://arxiv.org/abs/2601.18781] for the two neutrino spacings gives 1.4141 ± 0.0034 on today’s readings, where the root of 2 is asked for. It wasn’t on the list. It waits for step 5, with dice of its own.
- **Frozen first:** the list, the dice and the ten circuits, before any sum. Seven rules were tightened afterwards on the audit thread’s word, all of them against me, and they’re marked. I had met most of the matches in the first pass, so only the dice, light’s load and the circuits’ other statements were news to me.
- **Passed over:** at least a dozen other published relations, to get to these five. I kept no count when I picked them, so the luck numbers are kind to me. The ones I can name are in `after-the-freeze.md`.
- **Checked:** by nobody yet. The sums are in `ee-map/step3/`: `ring.py`, `luck.py`, `angles.py`, `reasons.py` and `counter_cases.py`. No try is spent, since nothing here is worked out from a voxel’s parts.

## Next

The ring says how three weights share, and not what a weight is made of. That’s step 4: every known way to make a weight, with the settings of each one counted. I stop here for your word.

