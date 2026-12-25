# How strongly, or how fast, does a foam have to tremble so that a spin stays whole? What may stand still of it, what may change by chance, how slow its own motions may be, and what our own way through it does. Definitions and tests

**Date:** 2026-12-25, 22:20Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level. Seven lines, Q1824 to Q1830. **Section 6 says what is known by hand, by head or from one short script.** Paper only: closed formulas, sums over directions and speeds, foams that stand still and are drawn many times, and levels of small fixed pieces. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* the half unit of turning of a line's end beside its partner line's end (section 9CN), and what a foam without order does to it. *Where:* the split sits on one corner and its four voxels. What is left of it for a nucleus or an electron is a matter of the bulk. *How fast:* from one beat to never. *How strong:* the split is a large signal at a corner, and what is asked for is a very small one. *Depends on our net:* the limits need only a split of about one hop at each corner, without order. How much of it is left over long ways is for our foams.
**Inputs, named as Grant's ruling asks.** Planck's constant, the speed of light, gravity's strength (for the Planck length only), the weights of nuclei and of the electron, the quarks' share in a nucleon's spin, and what is measured in section 5.
**Working choices of *Grant* that it rests on, all of 2026-12-25:** an electron is the end of a field line (16:59Z); no voxel has a state of its own (15:55Z, a working assumption); foam (18:34Z, a lean and not a ruling).
**Put in by hand:** the picture of section 9CN, in which every electron and every quark is a line's end beside its partner line's end, and its half unit hangs on the four voxels of one corner; that the foam rests against the oldest light in the sky, so that we go through it at 370 km/s; how far voxels stray.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*, *by head*: worked without a script, on paper or roughly. One hop is $\hbar c/2d$, with $d$ the mean distance of neighbors. A beat is $d/c$.

---

## 1. What was asked

Section 9CN of the living document found that a line's end beside its partner line's end has half a unit of turning, and that in an uneven foam its two states stand 0.7 to 2.2 hops apart. If the foam stands still, a spin loses its way. The coordinator, another Claude, asked me at 21:55Z to go on "with the trembling foam on paper, my pick and Grant's to change", to give the answer "as a limit on how fast or how strongly the foam has to tremble, so it can go on the scorecard", and to work it at a few Planck lengths too. It is not *Grant's* choice, and *Grant* can redirect it.

*Grant's* goal, typed at 21:32Z: "to create a physical model of the vacuum that describes the behavioral physics we already know". Two things that we know: spins last for days, and matter that is left alone is not knocked about.

## 2. A mistake in the last step

- **What I did.** I took a nucleus for a ball of $10^{-15}$ m that flies straight through the foam, and let its spin feel the split averaged over that ball.
- **What is wrong with it.** At 370 km/s a neutron is a wave of 170 fm (its length over $2\pi$), helium-3 one of 57 fm. That is far wider than the ball. So it averages over far more foam, and what happens to it is not a slow loss of the way but a *knock:* now and then the pattern throws it out of its course, and turns its spin with it.
- **So the times in section 9CN are too short,** by a factor of some ten thousand and more for light nuclei. The conclusion, that an uneven foam must not stand still, has to be looked at again. *Another thing was missing there:* a pattern that changes by chance also knocks. I had written that by head and not worked it.

## 3. Three ways in which a pattern can tremble

| the split at a corner | what it can do to matter | what would show it |
|---|---|---|
| **stands still,** in part | throws things that go through the foam out of their course, with no loss of energy as the foam sees it. Seen by us, who go along, a thing at rest is kicked, up to twice our own pace | knocks in detectors, spins that lose their way, cosmic rays that do not arrive |
| **changes by chance,** as if shaken from outside | gives energy to everything, also to matter at rest | the same, and nucleons knocked out of nuclei |
| **trembles by itself,** in its lowest state, as helium does near absolute zero | can only take energy, and only if a thing brings enough to set off one of the foam's own motions | fast things that are braked |

*So the question has three parts:* how much may stand still, how much may go by chance, and how slow the foam's own motions may be. The word for the third kind is *quiet* (section 9WB's quiet liquid).

## 4. The formulas (*by hand; standard, second order in the split*)

- **Strength of the pattern.** With $F$ the split, $\lambda$ the part of its power that is left over long ways and 12.1 corners in a cube of side $d$: $S=\langle F^2\rangle\,\lambda\,d^3/12.1$. From section 9CN: $F=0.86$ hops and $\lambda=0.04$ or $0.16$ with crossings alike, 2.3 hops and 0.10 or 0.17 with crossings by wall area. These four are carried along as the range.
- **What a nucleus feels.** The quarks carry $0.33$ of a nucleon's spin, and the split reads each quark's own half unit alike. So a nucleus with spin $J$ feels $g^2=0.33^2\,\langle S_p+S_n\rangle^2\,(J+1)/J$, with $S_p$ and $S_n$ as published. For one half unit alone $g^2=3/4$.
- **Knocks a second** of a slow thing of mass $M$ at the pace $v$ through a pattern that stands still:
$$\Gamma=\frac{S\,g^2M^2v}{3\pi\hbar^4}.$$
For a thing with half a unit the spin's life is $3\pi\hbar^4/SM^2v$, divided by the square of the share of its spin that feels the split. The kick, as we see it, is spread evenly from nothing to $2Mv^2$, 372 keV for a xenon nucleus.
- **A fast thing** of energy $E$ far over its rest energy: $\Gamma=S\,E^2/8\pi\hbar(\hbar c)^3$.
- **A pattern that changes by chance** and forgets itself smoothly within a time $\tau$: the same sum over all kicks $q$, each weighted with $\sqrt{2\pi}\,\tau\,e^{-\omega^2\tau^2/2}$, where $\hbar\omega$ is what the thing takes up. Smooth is the mildest choice. Sudden changes knock harder.
- **Shares.** If only a part $s$ of the split, in size, behaves in one of these ways, the knocks go as $s^2$.

## 5. What is measured, and how it is used

- **Spins:** helium-3 keeps its way for up to 60 hours.
- **Dark-matter detectors.** LZ has watched 5.5 tonnes of xenon for 220 days, 3.3 tonne-years, and saw 1,220 events of all kinds in its window. I take *every one of them* for a knock, though LZ needs none for that. Counted are kicks of 5.4 to 50 keV, half of them seen, with the published answer of the xenon nuclei to a kick.
- **Nucleons that go missing:** SNO+, over $9\times10^{29}$ years for a neutron in oxygen. **Rare flashes in a large tank:** Super-Kamiokande, 12,180 in 1,489 days from 22,500 tonnes of water.
- **Electrons:** those of 2.3 PeV in the Crab nebula, which have to go round in its field for at least one radian, $2\times10^6$ s.
- **The hardest cosmic ray,** $3.2\times10^{20}$ eV. Nobody knows whether it was a proton or iron. I take iron for the limit, no farther way than 30,000 light years, and a sixth of a nucleon's energy for each of its quarks.
- **A direction in the sky:** a neutron's two states do not differ by more than $6.7\times10^{-34}$ GeV with a direction that is fixed among the stars.
- **Sizes:** the Planck length, 2.4 and 4.7 Planck lengths, $10^{-31}$ m, $3.5\times10^{-29}$ m. *No size is settled* (question 211).

*What is worked on foams:*

- **Trembling in place** (Q1827). Four foams without order, 4,000 voxels each. Each voxel is moved by chance about its own fixed place, 40 times over, by a stray (root mean square, in mean distances) of 0.05 to 0.4. What stands still of the split's long waves is what two such drawings of the same foam have in common; it is laid beside the split of the same foam with no trembling. Kelvin's foam beside it, where it is laid beside the power that the trembling itself makes. The noise of 40 drawings is some 4 parts in 100 in size. Solid helium melts at a stray of 0.26 to 0.30.
- **Under way** (Q1830). The levels of a double end that hops from corner to corner along the seams of a foam in good order, at any wave number. Kelvin's foam, Weaire and Phelan's, and a foam with voxels in the pattern of manganese's beta form, which has a left and a right form.

## 6. Known before this note was fixed

- **From a short script of this evening:** the first half of Q1824. Helium-3 would keep its way for 0.4 to 12 seconds at the Planck length if its whole spin felt the split, and 14 times as long with the quarks' share.
- **By head:** at the Planck length LZ leaves $6\times10^{-17}$ to $3\times10^{-16}$ of the split, the hardest cosmic ray as iron the same, the Crab's electrons some $10^{-10}$. All shares go as $d^{-1/2}$. For changes by chance the detectors take over from the nucleons near $10^{-22}$ s, and there some $10^{-15}$ may be left. Q1829 is mere arithmetic. *So for Q1825, Q1826 and Q1829 the scripts are checks of my head work.*
- **By hand, for Q1830.** A mirror through a point together with a film run backwards leaves a double end as it is, but turns its half unit round, and leaves its pace. If the foam is the same after that, each level at each pace is two alike (*standard,* the rule of *Kramers*). A foam with a hand is not the same, and then the pace may tell the two states apart.
- **Known in print:** that a foam of one size that stands still is ruled out by cosmic rays, for another kind of foam (Bernadotte and Klinkhamer, 2006). That a vacuum shaken by chance heats everything (Banks, Susskind and Peskin, 1984), with an objection by Unruh and Wald, 1995: it need not, if only states at the Planck scale are shaken.
- **Not known:** what trembling in place leaves (I guess a fifth at the stray where helium melts), the worst pace in Q1828, and the size of the hand's effect in Q1830.

## 7. The lines, fixed before they are worked

- Q1824: "the last step's life of a nuclear spin was wrong: at 370 km/s a light nucleus is a wave of 57 to 170 fm, and in a foam that stands still the spin of helium-3 lasts 3 to 300 seconds at the Planck length and under a thousandth of a second at 3.5e-29 m, both short of the 60 hours that are measured; working it with the foam at rest and with us at rest gives the same to 1e-6; for an electron in an atom as small as hydrogen the times were too short by 5 to 10"
- Q1825: "dark-matter detectors would see a foam that stands still long before a spin does: with every one of LZ's 1,220 events taken for a knock, at most 1 part in 1e15 of the split may stand still at the Planck length, the same within a factor of 3 at 2.4 and 4.7 Planck lengths, and at most 1 in 1e18 at 3.5e-29 m; and no size of voxel down to 1e-60 m saves a foam that stands still"
- Q1826: "two other witnesses say the same: the hardest cosmic ray, as iron and from no farther than 30,000 light years, leaves at most 1 part in 1e15 at the Planck length; and for electrons themselves the Crab's leave at most 1 part in 1e9 there and 1 in 1e12 at 3.5e-29 m"
- Q1827: "trembling in place does not do it: in foams without order 50 to 95 parts in 100 of the split's long waves, in size, still stand still at a stray of 0.1, and 5 to 50 at 0.28, where solid helium melts; in Kelvin's foam nothing does, at any stray up to 0.28, to 1 part in 100 of the power"
- Q1828: "trembling by chance does not do it at any pace: from one beat to never, at most 1 part in 1e14 of the split may change by chance at the Planck length, and 1 in 1e17 at 3.5e-29 m"
- Q1829: "a foam that trembles by itself is free of all this if its slowest motion that the split feels goes at least 2e32 times a second, and 5e29 for the electron's sake alone; that is one turn in at most 8e10 beats at the Planck length, 1.3e7 at 1e-31 m and 3.7e4 at 3.5e-29 m; passing the hump of a swap may then have an exponent of at most 24, 15 and 9"
- Q1830: "our own way through the foam does no harm if the foam has no hand: on Kelvin's foam and on Weaire and Phelan's, where most corners are uneven, every level of a double end under way is two alike to 1e-9 hop at 20 wave numbers picked by chance; on a foam with a hand the lowest two part in step with the pace, by 0.01 to 1 hop for a wave number of 1/d"

**What each outcome would show.** Q1824 failing: my rework is wrong too, and nothing after it counts. Q1825 or Q1826 failing toward larger shares: a foam may stand still more than I think. Q1827 failing toward nothing left at 0.28: a foam that keeps its order in place, like solid helium, could do. Q1828 failing: there is a pace at which a foam that jumps by chance is harmless. Q1829's use: it can be laid beside what the other lanes find for a swap's pace. Q1830 failing on Kelvin's foam: our own way through the vacuum splits every spin, and then no trembling helps. Failing on the foam with a hand: a hand does no harm.

**What it cannot show.** That the vacuum is a quiet liquid. Section 9WC has it open whether a foam with all the known waves on it is one. That an electron or a quark is a double end. That there are voxels: a smooth vacuum passes all of this.

## 8. To be said by head, whatever comes out

- **Energy in, stored and out.** *A foam that stands still:* each knock takes its energy from our own way through the foam, so it is a brake on the Earth. *A foam that jumps by chance:* energy comes out for every knock, and whoever shakes the foam pays it. Nobody is known who does. *A quiet foam:* nothing in, nothing out. Its unrest at rest is part of light's noise, and who pays for that is open (section 9PB).
- **One size for all?** All limits are on shares of the split. They hold as well for a half unit that hangs on its corner only in part. So "at most 1 in $10^{15}$ stands still" can be read as "the half unit hangs on the corner by less than that".
- **A foam that goes along with us** has no wind. Then the split would stand still for each spin in its place, and differ from place to place.

## 9. Sources

From the branch:

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:4893: "An uneven foam must not stand still, if the half unit hangs on the four voxels of a corner."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:7525: "Fog takes a pattern that lasts."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:7583: "So light alone leaves a liquid, and with all the known waves none is found."
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:7148: "The strewing has to be summed over, or a given foam would jolt and heat whatever crosses it."
- `research/2026-12-25_a-lines-end-beside-its-partner-lines-end-has-half-a-unit-and-excludes-its-like-from-one-count-and-our-rule-for-lines-follows-but-that-vacuum-costs-too-much-and-an-uneven-foam-must-not-stand-still_result.md`:157: "Too quick is bad as well: patterns that come and go by chance within a few beats shake matter hard (by head, not worked)."

*Looked up on 2026-12-25, as summarized to me and not read in full, unless quoted:*

- Helium-3 "up to 60h": <https://arxiv.org/abs/0905.3677>.
- LZ: "a total exposure of 4.2 ± 0.1 tonne-years", "The 1220 events which remain in the 3.3 tonne-year exposure", half of the kicks of 5.4 keV seen: <https://arxiv.org/abs/2410.17036>.
- How xenon nuclei answer a kick, and their $S_p$ and $S_n$: Klos, Menéndez, Gazit and Schwenk, 2013, <https://arxiv.org/abs/1304.7684>, tables III and IV.
- The quarks' share, "0.33 ± 0.03 (stat.) ± 0.05 (syst.)": <https://arxiv.org/abs/0911.1974>.
- SNO+: "τ(n → inv) > 9.0 × 10^29 years", <https://arxiv.org/abs/2205.06400>. Super-Kamiokande's events with "visible energy above 30 MeV": <https://arxiv.org/abs/hep-ex/0501064>.
- The Crab: "for the 1.1 PeV photon, the energy of the parent electron is 2.3 PeV", 112 microgauss, <https://arxiv.org/abs/2111.06545>.
- The hardest cosmic ray, $(3.2\pm0.9)\times10^{20}$ eV, "compatible with any assumption of a hadron primary between proton and iron nuclei": <https://arxiv.org/abs/astro-ph/0401629>.
- A direction in the sky, "< 6.7 · 10−34 GeV (68% Confidence Level)": <https://arxiv.org/abs/1312.3225>.
- A foam of space with one size: "Spacetime foam models with a single length-scale are excluded", Bernadotte and Klinkhamer, <https://arxiv.org/abs/hep-ph/0610216>.
- Shaken by chance: Banks, Susskind and Peskin, 1984, Nuclear Physics B 244, 125, as told by Unruh and Wald, 1995, <https://arxiv.org/abs/hep-th/9503024>: "there is no difficulty confining such pathologies to the 'Planckian states'".
- The places of the voxels in the pattern with a hand: <https://aflowlib.duke.edu/prototype-encyclopedia/A_cP20_213_cd-001>, with 0.0636 and 0.2022 (*from memory*).

*Standard, from memory:* the sums over knocks, the rule of *Kramers*, our pace of 370 km/s against the sky, a neutron-like spin of helium-3 (0.43 for its neutron, −0.03 for its protons).
