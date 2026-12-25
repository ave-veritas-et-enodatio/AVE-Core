# Is 68:1 a count? Light's line made of nothing but the charged waves that load it, which counts are allowed, and what would rule it out. Definitions and tests

**Date:** 2026-12-25, 16:40Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eleven lines, Q1300 to Q1310. **None is worked by a script at this commit;** section 7 says what is known by head or from print. Paper only: levels of fixed nets, sums over them, and the textbook rule for how strengths change with scale. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* light, and every wave that carries a charge. *Where:* bulk, alike at every port. *How fast:* light far slower than a hop, but for the ring's jitter, which takes in all of light's waves. *How strong:* small signal, first order in one over the number of waves; the least energy of a block with any flux in it is large signal. *Depends on our net:* lines Q1300 to Q1304 are worked on four ports. The others hold on any net.
**Inputs, named as Grant's ruling asks.** **Planck's constant, which ties a wave's level to its beat.** Also: the measured strengths of light, the weak force and the strong force at 91 GeV; the weights and charges of the known particles; and that the electron's and light's top speeds are equal, an input that *Grant* has allowed by name.
**Working assumption** (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one. It is needed here. On a line with nothing of its own every voxel is exactly neutral at every moment while charges run freely through it. A voxel with a state of its own cannot do both.
**Put in by hand:** the hop and the row's numbers of section 9DL, taken over as they are; one common weight for all unseen particles.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Arithmetic*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, 16:10Z: "we need to keep drilling in on the 68:1 ratio. What electrical engineering, fundamental analysis tools, and first principles thinking can we apply here? We might have to think back to a Thevenin equivalent, but with a nonlinear portion." The project's coordinator proposed to ask whether light's line has no inductance and no capacitance of its own, so that its 377 ohms are only the sum of what loads it and 68:1 is a count. *Grant*, 16:11Z: "Yes start, but I think we should keep walking this". On whether there is still a highway with no traffic at all, *Grant*, 16:12Z: "My gut says no." That is a lean and not a ruling. So a line of loads only is the first version to test.

**What 68:1 is.** The electron's own resistance, one flux quantum $h/e$ over one charge, is $h/e^2=25{,}812.8$ ohms. Free space has 376.73 ohms. The ratio is $1/(2\alpha)=68.52$. Read the other way round: one quantum channel passes one over 25,812.8 ohms, and **free space passes as much as 68.5 such channels side by side.** So it is fair to ask what the channels are.

## 2. The circuit

- **Light's line at a port.** An angle, by which a charged wave is shifted on its way through, and the charge that passes. In general it has a store and a stiffness of its own: a capacitance $C_0$ and one over an inductance, $1/L_0$.
- **A load** is one kind of charged wave. An electric field makes the filled levels lean, which is a capacitance across the line. A magnetic field turns them, which adds to one over the inductance. Loads add (*section 9DM*).
- **The nonlinear part.** Each load is like a reverse-biased junction. Below its threshold, twice its rest energy for one pair, it only leans. Above it, it conducts, because pairs are made. The two are one thing: what a load adds to the capacitance at rest is the sum of all it would absorb at higher beats, each over its beat squared (*standard*, Kramers and Kronig). For the electron the threshold is 1.022 MeV.
- **Seen from one port** (*standard*, the black-box way of superconducting circuits): everything linear is one impedance with its noise, a Thevenin source, and what comes in whole units sits across it as the nonlinear element.
- **A line of loads only:** $C_0=0$ and $1/L_0=0$ at the voxel. Without a capacitance no net charge can stay on a voxel, not for a moment. Without a stiffness no flux costs anything. Whatever light has it gets from the traffic.

**What one load is worth** (*standard*). A wave of charge $Q$ adds $\frac{2}{3\pi}Q^2$ to $1/\alpha$ for every factor $e$ in scale between its own length and the voxel's, so 0.1471 $Q^2$ for every octave. One channel is 2 of $1/\alpha$. So for a line of loads only

$$68.5\ \text{channels}\;=\;0.0736\ \sum_{\text{kinds}} Q^2\times(\text{octaves between the kind's own length and the voxel}).$$

**So it is no pure count.** It is a count of kinds times a count of octaves. The octaves hold how light the charged particles are against a voxel. If this holds, 1/137 and the electron's lightness are one question and not two.

## 3. Definitions

- **Load, electric and magnetic side, endless row, hop:** as in section 9DM. The load is counted in $1/\alpha$ for a charge of one.
- **Lane:** one way through a port. *Grant*, 16:28Z, has chosen "Several lanes, one line in each". Here a lane is what section 9DM calls one wave of the row. What a lane that holds one line at the most adds to the line of itself is another thread's step (section 9DO) and is not asked here.
- **The three lines:** light's 137 is made of two, the weak force's and the rest of the charge's, and beside them stands the strong force's. The same quarks and leptons load all three. **If light's line is nothing but its loads, the honest demand is that all three are.**
- **Whole family:** electron, neutrino with its right half, up and down quark in three colors, all with the weak force's grip on one half only. **Pair of families:** one family and its mirror image. Only a pair can be heavy without the vacuum's coat.
- **The two sizes asked for:** a spacing of $3.5\times10^{-29}$ m, the most that four ports allow (section 9DN), and Planck's length, $1.616\times10^{-35}$ m, to which *Grant* is open "if it's geometrically justified". The voxel's level is $\hbar c$ over the spacing, $5.6\times10^{12}$ and $1.2\times10^{19}$ GeV.
- **Miss:** the largest of the three relative errors with which one choice gives the three measured strengths at 91 GeV, after its free numbers are set as well as they can be.
- **Quiet line:** no flux through any ring.
- **The mark at which a line freezes:** the plain line of the usual cubic net, in space and time, freezes at a stiffness of 1.011 (*published*, as quoted by Bennett, Laperashvili, Nielsen and
  others). To first order the flux through one of its squares then jitters by $1/(2\times1.011)=0.495$ square radians. I take the same jitter through a six-voxel ring as the mark on our net. That is a
  rule of thumb, like the one for crystals that melt, and good to a factor of two at best.
  *Added at 16:41Z, before any script was written:* the jitter meant in Q1304 is that of light's own waves, each with the capacitance and the stiffness that it has when it is slow. A line with
  no store of its own sets no bound to what jitters faster than the traffic can answer, so that part is left out.

## 4. Which counts are allowed, and why. Fixed now

Known particles only and heavy waves put in are kept apart.

| list | what is in it | why it is allowed | what is free |
|---|---|---|---|
| **Known** | the three families, the W and the Higgs | they are measured | nothing: both sizes are given |
| **Twins** | Known, and one unseen twin for each known half | a net with rules between neighbors only makes a twin for each half (*published*, 1981; sections 9HB and 9HC) | the twins' common weight |
| **Pairs, n** | Known, and $n$ whole pairs of families, $n=1,2,3,\dots,10$ | whole families load all three lines alike, and only whole pairs can be heavy without the coat. A fourth family that takes its weight from the coat is ruled out (*measured*) | $n$, and one common weight |
| **Lanes, N** | $N$ lanes a side at each port for each known kind | the trial of section 9DL, now with *Grant*'s lanes | $N$; the weight is the voxel's own level |

**Not allowed:** single odd charges; a family with parts of unlike weight; unlike numbers for unlike kinds; leaving the W out; a store or a stiffness of the line's own. With any of these every number could be met.

**The weight** of anything unseen has to be above 1.5 TeV (*measured*: heavy quarks in whole pairs are ruled out below 1.3 to 1.7 TeV).

## 5. What would count as what

Fixed beforehand.

- **68:1 is a count** if just one entry of the list meets all three measured strengths, each to 3 per cent. That is about what the rule used here leaves out.
- **It can be a count, and nothing picks it yet,** if more than one entry meets them to 10 per cent.
- **The line has something of its own** if no entry comes within 10 per cent, or if on the four-port net traffic alone does not hold a line up (Q1302 or Q1303 fails).

## 6. The lines, fixed before any is worked

On the four-port net, with code written anew:

- Q1300: "the tool: a wave in the middle of an endless row loads light's line by 0.312 on the electric side and 0.450 on the magnetic side, to 1 per cent, and a single light wave adds 0.147 for every octave, to 3 per cent"
- Q1301: "a pure count: on a line of loads only, all steps and stores made s times as strong leave the ohms as they are and make light s times as fast, for s from a half to two, to 1 part in 10,000"
- Q1302: "traffic alone holds a line up: with the row's waves and nothing else every twist of the line costs energy at every wave number, two moves of four, and the stiffness of a ring for the shortest light is at least a tenth of that for long light"
- Q1303: "and the line settles by itself with no flux through any ring: from 40 random starts on a block of 3 by 3 by 3 cells none ends lower than the quiet line, with the row's waves"
- Q1304: "there is a least traffic: by the jitter of a six-voxel ring, to first order in one over the number of waves, the line reaches the mark at which the plain line of the usual cubic net freezes when between 10 and 80 waves of unit charge cross each port; the known kinds are worth 8, so known traffic alone falls short of it"

With the measured strengths:

- Q1305: "known particles only are out at both sizes: they fill at most half of light's line at 3.5e-29 m and at most two thirds at Planck's length, and nothing of the strong force's line; one unseen twin for each known half does not mend it, because the strong force's line asks for more than 16.5 kinds of quark and has 12"
- Q1306: "the least number of whole pairs that fills all three lines, with their weight above 1.5 TeV, is three if second-order terms are counted and four if they are not"
- Q1307: "the three strengths pick the voxel's size by themselves: for each number of pairs from three to eight the best spacing lies between 1e-33 and 2e-30 m, under the four-port ceiling and over Planck's length; there the miss is under 10 per cent for each of them and under 2 per cent for none"
- Q1308: "at the two sizes asked for the miss is larger: 10 to 25 per cent at 3.5e-29 m and 20 to 45 per cent at Planck's length, for each number of pairs from three to eight"
- Q1309: "68:1 picks no one count: each number of pairs from three to ten comes within a factor of 1.5 of the best miss, each with a weight of its own, from the TeV range for the least up to a hundred-thousandth of the voxel's level or more for ten"
- Q1310: "if a mass slows all steps alike, the ohms of such a line stay as they are by themselves; if more waves gathered near a mass instead, 1/137 would shift by more than 1e6 times what clocks allow; and if space grew by stretching its voxels, 1/137 would drift by more than 1e4 times what clocks allow, so voxels have to be added and not stretched"

## 7. Known or expected by head, or from print, before this note was fixed

I have worked a good deal of this by head, so it is said in full.

- **Q1300** repeats section 9DM's figures by another way. **Q1301** is *arithmetic*: a line of loads only has one energy in it, the hop. **Q1310** is *arithmetic* on published limits.
- **Q1305.** By head: without the W about 50 of the 137 at $3.5\times10^{-29}$ m and 76 at Planck's length; with it 23 and 32. The first 8.1, or 5.9 per cent, have been seen directly between standing still and 91 GeV (*measured*).
- **A coincidence that I have seen and do not count.** Known particles and twins near 1.5 TeV, taken down to Planck's length, give light's line about 138 of 137, *if the W is left out.* The W is charged, and it is measured that it loads light's line, with the other sign. With it the sum is about 94. And the strong force's line stays empty. The list in section 4 is there so that such a hit cannot be picked.
- **Q1306 and Q1307** are partly *published*. R. Dermíšek (2012) found that three such pairs between 1 and 100 TeV give the three strengths to 8 per cent, starting from one large strength of 0.3 at $2\times10^{16}$ GeV. Mine starts from an empty line. By head, in first order, the best level is $1.6\times10^{15}$ GeV, a spacing of $1.2\times10^{-31}$ m, with a miss of 6.6 per cent for any number of pairs. In first order three pairs would have to weigh some 5 GeV, which is ruled out, and four some 20 TeV.
- **Q1308** by head, in first order: 15 and 28 per cent.
- **Q1302 to Q1304** I have not worked. I expect the first two to hold, because waves of this kind are known to give a stiffness of the right sign on the cubic net. **If one fails, light's line needs something of its own.** For Q1304 a rough guess is 35 to 50.
- **That lines of loads only are possible at all is published:** light out of the traffic alone in a model of spins (X.-G. Wen, 2001), the strong force from heavy colored waves alone (A. and P. Hasenfratz, 1992), and an exact match between electricity with an endlessly weak line and a magnet with many kinds of spin (Diamantini, Langmann, Semenoff and Sodano, 1993). **That too little traffic freezes is published too:** for the strong force on the usual cubic net it takes 52 kinds of light quark (de Forcrand, Kim and Unger, 2012), and for electricity some 30 kinds by one group (Dagotto, Kocić and Kogut), which another group disputes (Azcoiti, Di Carlo and Grillo, 1992).

**So the risk lies in Q1302, Q1303, Q1304, and in the second-order halves of Q1306 to Q1309.**

## 8. Not asked here

What gravity is. What a lane that holds one line at the most adds to the line of itself (section 9DO). Why light runs exactly as fast as the electron (the thread on the two top speeds). What the unseen particles would be, and what makes them heavy. Why there are three families. Anything about the inside of a voxel.
