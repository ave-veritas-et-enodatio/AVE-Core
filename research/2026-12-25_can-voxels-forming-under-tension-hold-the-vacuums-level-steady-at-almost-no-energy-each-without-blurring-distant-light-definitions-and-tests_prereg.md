# Can voxels forming under tension hold the vacuum's level steady, at almost no energy each, without blurring distant light? Definitions and tests

**Date:** 2026-12-25, 17:16Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` ·
**Lane class:** test note, hypothesis level, *mine*. Fifteen lines, Q1400 to Q1414. **None is worked by script at this commit.** Section 7 says which are known by head, which is most of them. Paper only: closed formulas, sums over redshift, one least-squares fit to published distances, levels of fixed nets, sums over pairs of waves. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* what keeps the vacuum's level steady while it grows, what one new voxel costs, and what growth does to light. *Where:* bulk, from one voxel to the whole sky. *How fast:* growth takes billions of years, light passes a voxel in $10^{-37}$ s, and most of the lines are about that gap. *How strong:* the smallest signal there is, the level itself. *Depends on our net:* said line by line; the lines on the level and the surveys do not.
**Inputs, named as Grant's ruling asks.** **Planck's constant,** in Q1408 to Q1411 and Q1414. Light's speed, the strength of gravity, the measured growth and make-up of the universe (Planck 2018: 67.4 km/s/Mpc, 0.315 matter, 0.685 dark energy, so a level of $5.25\times10^{-10}$ J/m³). All are measured numbers put in. **The height of the level is put in and not explained.**
**Put in, not derived:** the net with four ports; the spacing $d$ of $3.5\times10^{-29}$ m, which is the four-port ceiling, an estimate (section 9Z), with the Planck length beside it where it matters; that growth is new voxels at a fixed spacing (section 9A); that the medium's own energy is left out of gravity's sum, the old unsolved trouble (section 9EB); that a medium evens out at light's speed after a new voxel has come in; one place to happen for each event's own room (Q1409); edges that go no faster than light and weigh in gravity's sum though the medium itself does not (Q1413).
*Working assumption (Grant, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one.* Q1409 and the first half of Q1414 look at what it costs to go against it: a voxel that pops by chance, or that comes in with a state of its own.
**Nothing is said of what is inside a voxel.**
**Labels.** *Grant*: Grant's own words. *Standard*: textbook. *Published*: in print, looked up today through a page reader. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*, *identity*: could hardly fail.

---

## 1. Why this step, and by whose choice

*Grant* chose it. *Grant,* typed, 2026-12-25, 16:36:53Z: "New voxels appearing feels like cavitation. Or like a voxel getting too much energy and breaking into another one. I'm not sure. What do you think?" At 16:38:31Z: "If we had to step back and make a bulk equivalent circuit, what would the analysis tell us here?" The project's coordinator offered one question for a lane: can voxels that form under tension hold the level steady, at almost no energy each, without blurring distant light? It would fail if the level sags too fast, or if the flaws show. *Grant,* 16:39:36Z: "Start it". This reopens the dark-energy side that *Grant* had parked, for this one question.

**Two things to be tested in particular:** whether a clamp, as a Zener diode is one, really gives a steady level or only restates it; and whether cavitation that favors voids agrees with how evenly the expansion is measured to run.

**What the branch holds already.** A medium that grows with tension equal to its energy per volume keeps its density (section 9A, A1, an identity). Growth is new voxels, $6.6\times10^{-18}$ of the volume a second, and they have to come in cold and in order (section 9EB). With identical contacts fewer than one voxel in $2\times10^{24}$ may be out of place at $3.5\times10^{-29}$ m (section 9EE). If light rides the voxels' surfaces the pattern has to be kept, and it has to be hard, by $1.4$ to $5\times10^{45}$ Pa or more (section 9EF). "Boiling holds the push, not the weight" (section 9DC).

## 2. Words, defined

- **Level, $u$:** the energy per volume that gravity sees where there is nothing, dark energy. **Tension, $\tau$:** the pull per area of the same stuff. As a circuit: tension is a voltage and growth a current.
- **Steady:** the level does not change as the universe grows. In the surveys' word, $w=-1$, and $u$ changes by $-3(1+w)$ for each growth by a factor $e$.
- **Skin:** a make in which each new voxel is like the old ones and costs just its share of the level. Nothing has to be overcome and nothing is lost. A liquid's skin does that: pulled wider it pulls no harder, since the new skin is like the old.
- **Clamp:** a make in which voxels form only at a threshold tension that lies above a voxel's own cost. As in a Zener diode the surplus becomes heat. **Steepness $n$:** if the tension rises by one per cent, the rate rises by $n$ per cent. **Resistor:** $n=1$.
- **Stretch left over:** a tension from an old stretch, with new voxels that come in unstretched and thin it out. *By head:* the stretch falls as one over the volume. What it stores falls as the square of that, and with the heat that the new voxels set free the sum falls no slower than matter does.
- **Void-favoring, two kinds.** *Led:* voxels form faster in voids because gravity stretches space faster there. *Leading:* emptiness itself makes voxels form, at a rate that goes as $1-a\,\delta$, with $\delta$ the surplus of matter over the mean. Then the growth of voids is changed.
- **Pop:** new room that comes in at once, by chance. *Compact:* the new room fills its own place. *Thin:* it is shared over a patch much larger than itself. **Swelling:** a voxel that starts at no size and comes in over a time $T$.
- **Room of a voxel** on the four-port net: $8d^3/3\sqrt3=1.54\,d^3$.
- **Edge:** where a new sheet of voxels ends inside a pattern that is kept. A crystallographer's dislocation.
- **Energy shaken loose:** what a new voxel leaves behind in running waves, beyond its own standing cost.

## 3. The steady level, by head

1. If $dV$ of new stuff is made, the tension's work is $\tau\,dV$ and the energy grows by $d(uV)$. So $du/d\ln V=\tau-u$. The level is steady exactly if tension equals energy per volume. *That is an identity and names no cause.*
2. A skin has it with no threshold at all. A clamp holds the *tension*. If that lies above what a voxel costs, the surplus is heat. The heat is thinned by growth and fed by the clamp, and settles. In the sum of voxels and heat tension and energy per volume are then equal again, whatever the heat's own pressure.
3. **What a clamp adds to the identity.** A new voxel is called for once in $10^{54}$ beats of its neighbors. If tension is what overcomes the hindrance, with a rate as $e^{-(\tau_s/\tau)^k}$, $k=2$ for a bubble helped by heat and $k=3$ for one that tunnels (*standard*), so rare a thing goes as a very high power of the tension: $n=kB$, with $B=\ln(\text{tries}/\text{rate})$. The tries are the beats of one voxel ($B=125$) or those of a whole bubble (67). So $n$ lies between 130 and 380, and the level follows the growth rate only by its $n$-th root. *Rarity itself makes a clamp sharp.*
4. **What it does not give:** the height of the level.

## 4. Voids and directions, by head

1. In an empty void the growth runs at $\coth(H_\Lambda t)$ times the steady rate, today 1.26 times the mean. With a skin or a sharp clamp voxels form there 1.26 times as often because of that. It is what a constant level gives in the standard account, so it cannot disagree with evenness.
2. If emptiness leads, matter in a void is thinned by the extra voxels as well as by gravity. The measured pace of that, $f\sigma_8$, bounds $a$.
3. A net with the symmetry of a cube, pulled evenly, grows alike in all directions. Any lean would show in the early sky as a pattern of two warm and two cold sides.

## 5. One voxel, by head

1. The level's worth of one voxel's room is $2\times10^{-76}$ eV. One voxel's own beat is worth $6\times10^{21}$ eV.
2. A step that happens by chance and gains $\Delta E$ goes forward, on balance, at most $\Delta E/h$ times a second for each place where it can happen. It is the quantum of conductance, $e^2/h$, in other words (*standard* for one channel). One place for each event's own room is *put in.*
3. **Light against pops.** The room $\Delta V$ that comes in at a distance $b$ from a ray shoves the medium at the ray by $\Delta V/4\pi b^2$. Pops at random then shift the light's path by $\sqrt{3HL\,\Delta V/8\pi c\,b_0}$ (r.m.s.) over a way $L$, and turn the ray by $\sqrt{(HL/c)\,\Delta V/2\pi R^3}$, with $R$ the width of the patch and $b_0$ the larger of $R$ and the wavelength.
4. **A pattern that is kept** cannot take in one voxel here and one there. New voxels come in as sheets, and sheets have edges. Edges no faster than light have to be $3H/dc$ long in each volume. In a stuff of hardness $K$ an edge weighs $Kd^2\ln(\cdot)/4\pi(1-\nu)$ for each length (*standard*).
5. **Published kin.** Foster and Jacobson (2004) added points to a row of points, and each brought in an energy of the order of one hop's quantum, growing with the logarithm of the count. They held that against it. Their points came in at once. How it goes if a point swells up slowly they leave open. *By power counting* the lowest thing a small spot can do to a plain wave has two fields and two derivatives, so the energy falls with $T^{-3}$ on a row and $T^{-7}$ in space.

## 6. The lines, fixed before any is worked by script

*The leads from chat.*

- Q1400: "the level read as an electric field is 10.9 V/m, 342 dB under 1.32e18 V/m; each voxel gets a new neighbor once in 4.8 billion years on average and their number doubles in 3.35 billion, 3.1 for 73 km/s/Mpc; the newest published fit with one constant w, -0.995 +- 0.019, leaves the level at most 9 per cent of change since redshift 1 at two sigma, and the four published fits with two numbers have it 7 to 19 per cent higher at redshift 0.45 than today"

*Steady, and why.*

- Q1401: "a skin is steady with no threshold; a clamp is steady too once its heat is counted: from any start the sum of voxels and heat comes to tension equal to energy per volume, with 1 per cent of the first miss left after 1.6 factors of e of growth, for a heat with a pressure between nought and a third of its energy"
- Q1402: "a clamp has a steepness of 130 to 380 by rarity alone; the level then falls by 0.29 to 0.83 per cent from redshift 2 to today and by 2.6 to 7.5 per cent since the early sky's light; w lies above -1 by 0.0004 to 0.0012 today and never under it"
- Q1403: "put to DESI's second release and the early sky's three numbers, a resistor fits worse than a steady level by more than 40 in chi squared and a stretch left over, thinned as matter is, by more than 1,000; a clamp of steepness 130 or more differs from a steady level by less than 0.5; at two sigma the steepness is at least 6"
- Q1404: "on the same data a level with two free numbers, w0 and wa, fits better than a steady one by 5 to 12; it rises and then falls; no skin, no clamp and no resistor does that at any steepness, so if the surveys' hint firms up all of them are out"

*Voids and directions.*

- Q1405: "led by gravity, an empty void gets 1.2 to 1.3 times as many new voxels as the mean today; a clamp's tension there is higher by less than 0.3 per cent, and that changes the pace at which matter gathers by less than 1 per cent"
- Q1406: "if emptiness leads, the measured pace leaves a under 0.03 when it began with dark energy and under 0.01 when it has always been so; voxels that form only where it is empty, a = 1, would make voids empty three to seven times as fast as gravity does, which is out"
- Q1407: "a net with the symmetry of a cube grows alike in all directions under an even pull; the early sky leaves any lean toward one direction less than 1 part in 100,000 of the growth"

*One voxel, a pop, a pattern.*

- Q1408: "the level's worth of one voxel's room is 97 to 98 powers of ten under one voxel's own beat, and light's own noise that each new voxel brings along is worth 1.0 to 1.4 of that beat for one plain wave, so something else has to pay it back to 1 part in 1e97; the level's work on a patch passes the patch's own quantum only above 0.09 mm; in a medium as hard as its spacing suggests one voxel more or less changes the tension by the whole level in any patch narrower than 12 to 14 km"
- Q1409: "voxels that pop by chance one at a time are too slow by 1e44; an event has to bring in at least 8e-42 cubic meters at once, a ball 2.5e-14 m across, some 1e44 voxels"
- Q1410: "a bubble as in a liquid, which has to win against its own skin, would be 0.4 to 0.6 mm across at this tension"
- Q1411: "for light of 7 TeV to arrive as a burst from 2e25 m away a sudden compact pop has to be under 5e-19 m across; with Q1409 no size is left, by more than 4 powers of ten, and Q1410 is out by more than 14; thin pops of the size of Q1409 pass if each is shared over a patch at least 1e-9 m wide"
- Q1412: "new voxels that become part of the pattern shift the way of light by less than 1e-33 m and do no harm; at 3.5e-29 m they have to do so within 1e-7 s, at the Planck length within 1e4 to 1e5 years; if every row of voxels grew by itself the ways of two rays would differ by centimeters"
- Q1413: "in a pattern that is kept and grows by sheets there are at least 600 m of edge in each cubic meter at 3.5e-29 m; if they weigh no more than the level the pattern is no harder than 1e43 to 2e44 Pa, under section 9EF's 1.4e45; the two meet only for a spacing under 3e-30 m, and a pattern as hard as its spacing suggests, 2e88 Pa, is out at every spacing between the Planck length and 1e-28 m"

*The energy of one new voxel.*

- Q1414: "a newcomer put in at once with a state of its own shakes loose 0.02 to 3 hops' quanta (hbar c/d) on the four-port net, and on a row an amount that grows as the logarithm of the row's length over 2 pi; one that swells up over a time T shakes loose an energy that falls as the power -3 of T on a row and -7 on the four-port net, both to 0.3; with light allowed less than 7 billionths of the level a voxel then has to take at least 1e-27 to 1e-24 s to come in, which leaves room under the 1e-7 s of Q1412"

## 7. What I know beforehand

- **Could hardly fail:** Q1400, Q1401, Q1407, Q1408, Q1410, and the powers in Q1414. They are arithmetic, identities or power counting. I have all of them by head.
- **Worked by head, so half known:** Q1402, Q1405, Q1406, Q1409, Q1411, Q1412, Q1413.
- **Could go otherwise:** Q1403 and Q1404, which are a fit of mine to published numbers; Q1406's second bound; **Q1413, the line where growth meets what the branch asks of the pattern;** in Q1414 the size of the shock on four ports and the shortest time.

## 8. When the idea fails

Fixed beforehand:

- **The level sags too fast** if no make in Q1401 stays within what the surveys allow in Q1403. *I expect the skin and the clamp to stay within it.*
- **The flaws show** if no way of coming in is left between Q1409, Q1411, Q1412 and Q1413. *I expect that sudden compact pops are out, and that thin or slow growth is left. In a pattern that is kept I expect it to fail at the spacing of $3.5\times10^{-29}$ m.* If it is left only under a condition, the note says "in part" and names the condition in its first lines.
- **A clamp only restates the level** if nothing follows from it that the identity does not give. *I expect that Q1402 is such a thing, too small to be measured today.*
- **"At almost no energy each"** counts as shown only if a make gives it. If it has to be put in, the note says so.

## 9. What this cannot show

- That there are voxels, or that dark energy is made of their growth. A plain constant level in a smooth vacuum passes every line on the sky.
- Why the level has its height, and why the vacuum's own noise does not weigh.
- What happens at the edge of a sheet, in a pop or in a void beyond first order.
- How the medium takes part in gravity. Dark matter and black holes stay parked.

## 10. Sources

From the branch:

- `research/2026-12-23_what-sets-the-level-not-the-whole-net-an-open-net-cannot-rest-at-the-law-the-bending-needs-and-growth-is-new-spheres_result.md`, A1 and B5.
- `research/2026-12-24_the-books-heat-story-keeps-heat-as-scramble-an-arrow-from-counting-and-growth-at-steady-density-but-loses-its-latent-heat-its-melting-point-equal-sharing-and-the-second-law-at-a-black-holes-edge_result.md`: light may take up less than $6.8\times10^{-9}$ of the level.
- `research/2026-12-25_a-vacuum-that-flows-can-still-carry-light-and-gravitys-waves-on-paper-if-lines-never-end-and-no-angle-is-missing-where-there-is-no-mass-its-contacts-cannot-be-identical-parts-and-such-a-stuff-has-no-yield-point_result.md`:35, the shares out of place: "one in $3\times10^{28}$, one in $2\times10^{24}$ and one in 200,000", at $8.6\times10^{-28}$ m, $3.5\times10^{-29}$ m and the Planck length.
- `research/2026-12-25_light-does-not-survive-on-a-voxel-surface-with-no-pattern-though-the-one-light-electron-does-so-the-vacuum-keeps-a-pattern-and-a-hard-one-since-an-electric-field-pulls-on-the-surface-that-carries-it_result.md`:130: "The pattern then has to hold with at least 1.4 to $5\times10^{45}$ Pa for $2\times10^{-25}$ s."

From AVE-Core, read only:

- `manuscript/ave-kb/vol3/cosmology/ch04-generative-cosmology/lattice-genesis-hubble-tension.md`:10: "metric expansion is modelled as the discrete, real-time **crystallisation** of new electromagnetic nodes."
- `manuscript/ave-kb/vol3/cosmology/ch04-generative-cosmology/phantom-energy-equation-of-state.md`:20: "this fundamental generative ratio guarantees a stable **Phantom Energy** state ($w < -1$)." Q1401 and Q1402 give the other sign.

Published, looked up today through a page reader that works from stored copies:

- DESI's second release, distances and fits: [arXiv:2503.14738](https://arxiv.org/abs/2503.14738). One constant $w$: $-1.055\pm0.036$ with the early sky, $-0.995\pm0.023$, $-0.997\pm0.027$ and $-0.971\pm0.021$ with three sets of supernovae. Two numbers: $w_0=-0.838\pm0.055$, $w_a=-0.62$ and up to $-0.667\pm0.088$, $-1.09$.
- The same with recalibrated supernovae: [arXiv:2511.07517](https://arxiv.org/abs/2511.07517): $w=-0.995\pm0.019$; $w_0=-0.803\pm0.054$, $w_a=-0.72\pm0.21$, 3.2 sigma.
- DESI's newest, [arXiv:2607.27410](https://arxiv.org/abs/2607.27410): 2.7 sigma with the early sky and 3.2 with supernovae.
- The early sky's three numbers and their spread, as listed in [arXiv:2608.23633](https://arxiv.org/abs/2608.23633). That paper fits levels that run with the growth rate, and finds them mildly preferred.
- Points added to a row of points: B. Foster, T. Jacobson, [arXiv:hep-th/0407019](https://arxiv.org/abs/hep-th/0407019).
- Growth around voids and galaxies: [arXiv:2303.06143](https://arxiv.org/abs/2303.06143), $f\sigma_8=0.464\pm0.017$ at redshift 0.52.
- Evenness by direction: [arXiv:1605.07178](https://arxiv.org/abs/1605.07178), today's shear under $4.7\times10^{-11}$ of the growth rate; [arXiv:1909.05111](https://arxiv.org/abs/1909.05111), the sky's largest pattern as an uneven growth, an eccentricity of $8.32\times10^{-3}$.
- Light of up to 7 TeV from a burst at redshift 0.151: [arXiv:2402.06009](https://arxiv.org/abs/2402.06009). Light of 31 GeV from redshift 0.903, within 0.86 s of the burst's start: [arXiv:1002.0349](https://arxiv.org/abs/1002.0349).
- Random path lengths in a foam: [arXiv:1411.7262](https://arxiv.org/abs/1411.7262): a way that wanders as the square root of its length is ruled out.

*From memory, not looked up:* the tunneling and heat laws for a bubble; the weight of an edge in a crystal; the quantum of conductance; the length of a sound wave's way in the early sky as a power of what fills it.

Scripts will go to `research/2026-12-23_spherical-voxel-working-scripts/grow/`.
