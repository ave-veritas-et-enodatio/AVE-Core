# The vacuum's ideal circuit, version 2, a foam of voxels with a capacitor in each wall and a coil round each seam: how far do its parts hold? And can trapped flux against charge, a magnetic bearing, hold a wall's gap open? Definitions and tests

**Date:** 2026-12-25, 20:26Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eleven lines, Q1929 to Q1939. **None is worked by a script at this commit;** section 6 says which I have by hand, and that is most of them. Paper only: waves of fixed foams, one wave number at a time, small matrices, sums. No engine, nothing stepped in time, nothing weighed by chance (foams without order are drawn by chance and then only solved), no file on `main` edited, no claim minted.

**Tags.** *Kind:* light on a foam of voxels that are each at one potential, and what holds their walls apart. *Where:* rules of one wall, one seam and one voxel; each line says whether its result is one wall's or the foam's. *How fast:* from rest to light's end at the voxel's own beat. *How strong:* light is **small signal.** Trapped charge and flux are **large signal.** *Depends on our net:* no. Every number names its foam.
**Inputs, named as Grant's ruling asks.** Light's speed and 377 ohms. **Planck's constant and the electron's charge,** which make charge and flux whole; so 1/137 is put in. The spacing $7.0\times10^{-32}$ m wherever a number needs a scale. It is borrowed: it is the most that *version 1's* box allows for the fastest electrons (section 9YA, corrected 20:12Z). No limit for foam is worked here. Every value goes with the spacing: capacitors and coils in proportion, beats the other way.
**Put in by hand:** foam (*Grant's* lean, not a ruling); one potential throughout a voxel (*Grant's* picture, 18:56Z); a wall that stores as a plate capacitor, area over gap (question 210, *Grant* has not ruled); walls as thick as one fixed share of the distance between middles; no losses.
**Working assumption** (*Grant*, 2026-12-25: no voxel has a state of its own, only the whole vacuum has one). Used for light, whose waves belong to the whole foam. The bearing gives walls a fixed charge and a fixed flux. That is a sharp large-signal state and goes against it, and it is done on purpose, to give the bearing its best case.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By hand*: worked without a script. *Identity*, *arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, project chat, typed 2026-12-25, 20:14Z: "How would the wall store energy? what mode? what waves? how is it coupled or is it and to what? and do we need a new vacuum ideal circuit model?" And 20:15Z: "map the missing pieces of what the model lacks to this ideal magnetic gear/new picture. What's the obvious mappings trying to overcome the common i2r losses instinct".

**The steps are the coordinator's picks from that, not Grant's.** First, to make the foam cell version 2 of the circuit, with every part's value, corner and range, and to mark its gaps. Second, in its words, "a magnetic bearing for the gap. Trapped flux of whole counts pushes the plates apart and charge pulls them together. Is there one gap where they balance, is it stable, and what does it do to 377 ohms? Check whether the answer only repeats h/e² over 377 ohms, which would make it a relabelling and no result."

**Another step of this project has done the first part of the bearing by hand** ("Document the key vacuum framings", 20:20Z, un-audited): one balance, stable, the root of coil over capacitor equal to flux over charge, 97 charges for each whole flux on cubes, no hole in a solid voxel for flux to be caught in. I had the same by hand before I read it. The lines below say it once more, so that it is worked twice, and go on from there.

## 2. Words

- **The net of lumps:** each voxel a node. Each wall a capacitor $C=\varepsilon_0A/h$, with $A$ its area and $h$ the distance between its two middles. Each seam a coil $L=\mu_0T/s$ for the ring of three walls round it, with $T$ the area of the triangle of the three middles and $s$ the seam's length. *This is the Volume 9 step's net, 19:10Z.*
- **The walls themselves:** the same foam with a smooth voltage on every wall, as in section 9YB. A lump is right as long as the voltage across a wall is the same all over it.
- **Share** $\kappa$: a wall's thickness over $h$. $Z_w$: the wall's own ohms. $c_w$: its own speed, $\sqrt2\,c$ for thin walls. $d$: the cube root of a voxel's room.
- **Bearing:** a wall that holds a fixed charge $Q$ on its two sides and a fixed flux $\Phi$ along its gap, and whose gap is free to move. $n$ charges and $m$ whole fluxes: $Q=ne$, $\Phi=mh/e$.
- **A way to trade thickness:** any pattern in which some walls get thicker and others thinner. A foam with $W$ walls has $W$ independent ways. A way is **held** if the energy goes up in second order, **slack** if it does not change, and it **runs away** if it goes down.
- **Slow:** slower than the beat at which the gap itself would swing.
- **Holder:** anything else that keeps the gap, with a stiffness counted in units of the trapped flux's own.

## 3. What would count as what

| Answer | if |
|---|---|
| **Version 2 is a circuit of lumps that can be trusted** | Q1929 and Q1930 hold: known light at every beat ever seen, with a margin that has a number |
| **The bearing explains 377 ohms** | Q1932 fails: the count comes out by itself |
| **The bearing only restates it** | Q1932 holds: ohms are flux over charge times a shape |
| **The bearing can hold a foam's walls** | Q1933 or Q1934 fails |
| **Something in light keeps walls alike** | Q1936 fails in its second half |

## 4. The lines, fixed before any script

**The parts**

- Q1929: "on Kelvin's foam at 7.0e-32 m a large wall is a capacitor of 2.9e-43 F, a small one 9.8e-44 F and a seam a coil of 1.11e-37 H; a voxel owns 4 large walls, 3 small ones and 12 seams; this net has two waves from 0 Hz, at light's speed and 377 ohms, to 1e-5 at a thousand voxels to a wave, and three quarters of light's electric store sits in the large walls whichever way it runs"
- Q1930: "the net of lumps follows the waves in the walls themselves to 1 per cent up to a beat between 0.1 and 0.25 c/d, 4e38 to 1.1e39 Hz, at least 400 million times the highest light seen, and at the end of light's band it is off by 5 to 40 per cent; besides light a voxel has four more waves of its walls and seams, none of them under 0.4 c/d"

**One wall as a bearing**

- Q1931: "a wall that holds a charge Q and a flux F has exactly one gap at which push and pull are even; it is stable; both stores are equal there, the root of coil over capacitor is F/Q whatever the wall is made of, and the store is n times m quanta of light going round the wall"
- Q1932: "if every wall of a foam is held so, light's ohms are a shape times F/Q and nothing of the wall is left in them: 1.41 on cubes, 0.35 to 0.87 for the walls of Kelvin's foam. So 377 ohms takes 97 whole charges for each whole flux on cubes and 24 to 60 on Kelvin's, and one against one gives 9,000 to 37,000 ohms. It turns 1/137 into a count and does not explain it"

**The bearing in a foam**

- Q1933: "where each voxel is at one potential, a wall that gets thinner draws charge from the voxel's other walls. If every wall keeps a flux of its own, then at most one way per voxel to trade thickness is held and all others are slack to second order: 6 of 7 on Kelvin's foam, 85 to 88 per cent on foams without order. If the flux may choose among the three walls of its seam, the ways that were slack run away"
- Q1934: "a gap that nothing else holds follows every slow signal, and then the wall is neither a capacitor nor a coil for it. Along a line of such walls slow light runs one way only, with the trapped stream; against the stream it gets (K-1)/(K+1) of the speed, with K the stiffness of another holder over that of the trapped flux. So a foam held open by bearings alone has no light in it as we know it"
- Q1935: "voxels that are islands can not trap flux: a set of conductors keeps as many separate fluxes as it has independent closed rings, nought for islands and six per voxel on Kelvin's foam if every wall carries current without loss; and that is the locked side of section 9YB, which mirrors light"

**What light itself does to a gap**

- Q1936: "if all walls get thicker by one and the same share no beat of light changes, so neither a wave nor light's noise pushes or pulls there. But light's noise does not keep walls alike either: counted in the logarithm of the thickness, its second derivative is negative for at least nine of ten ways to trade thickness between walls, on Kelvin's foam and on three foams without order"

**The other marks on the drawing**

- Q1937: "if the electron's halves are the two ways round of one winding on a wall, and its weight a small unevenness that turns one into the other, then at 7.0e-32 m that unevenness is -375 dB at a voxel. A line that lost one part in 1e11 of its energy in each of a voxel's own swings, as the best cavities do in theirs, would hide it by 150 to 160 dB, a line without loss does not. And it can not be light's own winding: light would then have a floor at 1.2e20 Hz, and its measured floor is at least 5e23 times lower"
- Q1938: "if capacitor and coil of every part go up by one and the same share, all waves slow by that share and the ohms stay, as gravity asks; if the walls' share changes instead, the speed stays and the ohms change by that share, which is what must not happen: clocks allow it to be at most 4 parts in 1e8 of the sag"

**Energy**

- Q1939: "on the net of lumps a running wave has half its store in the walls' capacitors and half in the seams' coils, and what flows is the store times the pulse's speed, to 1e-9 and 1e-6; a bearing on every wall that gives 377 ohms stores 1,000 to 2,500 times light's noise, and nothing pays for it"

## 5. How each is worked

- **Q1929, Q1930, Q1939, first half:** the net of lumps as one matrix for each wave number, on cubes, Kelvin's foam and foams without order from the library of section 9YB. For the range it is laid beside the waves in the walls themselves, by that library, on the same foam, in three main directions and one oblique one.
- **Q1931, Q1932:** by formula, and by a search for the lowest store that does not use the formula. The flux through a wall is counted over its full width across the field; for a six-sided wall that width depends on the direction, which gives the range.
- **Q1933:** the store as a function of all gaps. The charges on the walls are found anew for every set of gaps, with the voxels' own charges held. Second derivatives by finite steps, and a count of the ways that are held, slack and running away; beside it the closed form of section 6.
- **Q1934:** three equations for one line, charge, flux and gap, with the gap's own mass; its waves for each wave number.
- **Q1935:** a count of rings in the pattern of voxels and walls, by the rank of a matrix.
- **Q1936:** the sum of half the beats of all waves of the net of lumps, over an even grid of wave numbers, as a function of the walls' thicknesses. At a voxel's own beat the lumps are only rough, so the sign is asked for and not the size.
- **Q1937, Q1938:** arithmetic, and the net of lumps with changed parts.

## 6. What I have by hand, and where it could fail

- **By hand:** Q1929 but for the closeness of the waves, Q1931, Q1932, Q1934, Q1935, the first half of Q1936, Q1937, Q1938. The scripts look for slips of mine.
- **Q1933 by hand:** let $u_w$ be the electric store of wall $w$ and $y_w$ the share by which its gap grows. With $z_w=\sqrt{2u_w}\,y_w$ the change to second order is $\tfrac12|(1-\Pi)z|^2$. $\Pi$ picks out the part of $z$ that runs in closed loops from voxel to voxel. The rest is a difference of one number per voxel, so it has at most one way per voxel. *That proof is mine and nobody has seen it.*
- **Why Q1934 matters:** a balance of two forces that both come from light's own field gives way to light's own field.
- **Could fail:** all numbers of Q1930, the second half of Q1936 (I expect the sign from layers of alike speed and unlike ohms, where the noise is lowered by whatever is mirrored), the sizes in Q1939.
- **A bearing whose flux is not light's** is not covered. It would need a second field whose light is mirrored. Q1934 would not touch it. *By hand only, and no line.*

## 7. Energy ledger, as far as it can be written now

*In:* light from outside. *Stored:* half in the walls' capacitors, half in the seams' coils. *Out:* the same power. *Not paid, as before:* light's noise, 2.4 to 2.6 of $\hbar c/d$ a voxel, and whatever holds the walls open. *New:* a foam without loss does not settle. A gap that swings about its place sheds its energy as light if its neighbors are at rest. If all gaps swing alike there is no outside to shed it to. So "it settles at" needs a drain, and this step has none.

## 8. Sources

- The seam's net and its two waves: `volume-9-through-foam_note.md` in the project's own files, 19:10Z. The walls themselves, light's noise, the lock: section 9YB. Version 1: section 9YA.
- Charges at which one voxel makes a pair: section 9TC (59 to 86, on four ports at $8.9\times10^{-31}$ m).
- Clocks and the sag: <https://arxiv.org/abs/2010.06620>, as handed on by the framings step (20:17Z). I read it before I use it.
- Light's floor: Particle Data Group, $2.4\times10^{-4}$ Hz. Highest light seen: $3.735\pm0.411$ PeV, <https://arxiv.org/abs/2512.16638>.

## 9. What this can not show

That voxels exist. Why 377 ohms. What a wall is made of. How an electron runs on this foam: its halves are marked on the drawing and not worked. Color is marked by what the quark step found and not worked either.

**Nothing here is a ruling.**
