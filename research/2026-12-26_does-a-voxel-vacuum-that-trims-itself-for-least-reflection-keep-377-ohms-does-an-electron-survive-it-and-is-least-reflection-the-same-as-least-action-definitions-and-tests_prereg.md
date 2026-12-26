# Does a voxel vacuum that trims itself for least reflection keep 377 ohms, does an electron survive it, and is least reflection the same as least action? Definitions and tests

**Date:** 2026-12-26, 19:15Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Twenty lines, Q2500 to Q2519. **No script of this step has run at this commit.** What I know already comes from algebra by hand, and section 6 says which lines that leaves open. Paper and small numerical nets only: levels of nets that stand still, scattering, downhill searches, and two short runs stepped in time (Q2503, Q2516 and Q2517). Not the AVE engine. No file on `main` edited, no claim minted.

**Whose choice.** *Grant*, typed 18:42Z: "Yes test the rule." That was a yes to the coordinator's test: does a voxel vacuum that trims itself for least reflection settle at walls and seams shifting together, so that 377 ohms holds, and does an electron survive it? It goes back to three messages of *Grant*'s, typed 17:32Z and 17:33Z: "What makes sense for gravity being common mode? Common to what offset? A prestrained one right", "Is this our action of minimization?", "If you looked at AVE, I'm pretty sure it would tell you that our action minimization is impedance mismatch or reflection minimization." The coordinator asked for one thing to be settled first: whether least reflection is the same rule as ordinary least action. The cut into lines is mine.

**Tags.** *Kind:* light's own waves on a net of walls and seams, and the zero-point noise of those waves; an electron's wave in the last block. *Where:* the bulk, from voxel to voxel; near a body in Q2509; at one electron in Q2516 to Q2519. *How fast:* the ohms stand still or change slowly; Q2512 asks how fast a trimming can be. *How strong:* small signal on a steady background, except the mirrors of Q2516. *Depends on our net:* the signs should not; the figures of Q2505 to Q2508 do.
**Inputs, named as *Grant*'s ruling asks.** **Planck's constant: without it there is no noise, and the second block is empty.** Light's speed, the strength of gravity, 1/137, the electron's weight, measured limits from clocks and from falling weights. The voxel's width $3.5\times10^{-29}$ m is the branch's ceiling, not a measurement.
**Put in by hand:** that a wall is a capacitor and a seam a coil; that light's waves stop at the voxel's own rate, one wave for each pair of wall and seam; the steady counter-pull of section 2.
**Working assumption set aside for this test.** *Grant* (2026-12-25): no voxel has a definite state of its own. To see whether a rule brings walls and seams into line, each wall and each seam has to be free to be out of line. So they are given a value of their own here.
**Labels.** *Grant*, *the books*, *standard*, *published*, *mine*, *by head*, *arithmetic* (could hardly fail), as in the notes before.

---

## 1. What the books say

- *The books,* `manuscript/common_equations/eq_axiom_3.tex`: "The substrate evolves to minimize the reflection coefficient $|\Gamma|^2$ at every internal impedance boundary", with $\Gamma=(Z_2-Z_1)/(Z_2+Z_1)$. The same file calls the step from least action to this "**ASSERTED --- an underived dynamics leg**", since 2026-08-10. So does the status line of `axiom-register.md` (:174). Its line :173 still says "The two are equivalent".
- `axiom-register.md` (:231) names the open question: "*does the engine evolve toward reflection minima?*" This step asks it of a bare net and not of the engine.
- The same file says the medium is lossless: no term in it burns energy. A lossless medium does not settle by itself. It can only send the surplus away as waves.
- *Earlier on this branch:* gravity as a sag that slows walls and seams alike and leaves the ohms alone (section 9WA). Noise at a voxel's edges (section 9HG, line Q1101): "in a row, noise always favors a step, by 0.110 r squared times hbar over the time that a piece takes". Contacts that are uneven by one per cent make fog unless voxels are near the Planck length (section 9Z).

## 2. Words, defined

- **Wall** (two voxels meet): a capacitor $C$. **Seam** (three meet): a coil $L$. A **chain** is a row of them in turn, one wall and one seam to a **cell**. On the chain $\omega_0=1/\sqrt{LC}$ is the voxel's own rate; its waves run up to $2\omega_0$.
- **Ohms** $Z=\sqrt{L/C}$. **Delay** $n=\sqrt{LC}$ for each cell. Write $\ln L=g+s$, $\ln C=g-s$. Then $s$ is what the ohms are off by and $g$ what the delay is off by. *Walls and seams shifting together* means $g$ moves and $s$ does not: *Grant*'s common mode.
- **Share sent back** $\Gamma^2$. For a small step of the ohms $\Gamma=\Delta s/2$, whatever the direction, if the delay is the same on both sides.
- **Push:** what least action gives a wall or a seam that is free to move. At a fixed wave the push on $\ln C$ is the electric energy in the wall, $w_e$, and on $\ln L$ the magnetic energy in the seam, $w_m$. So the push on the delay $g$ is $w_e+w_m$, all the energy there; the push on the ohms $s$ is $w_m-w_e$, which is nought for a wave that only runs one way.
- **Hum:** the zero-point waves, half a quantum of each. Its energy is $\tfrac{\hbar}{2}\sum\omega$ over the waves of the net.
- **Steady counter-pull:** the hum pushes every wall and every seam toward larger values. A steady pull on each, as strong as the hum's push at the even state, holds it. That is *Grant*'s prestrain in its softest form. **Even state:** all walls of a kind alike, all seams of a kind alike.
- **The rule, wall by wall:** every place shifts its ohms toward its neighbors', by going down the slope of the sum of $\Gamma^2$ over all junctions. **The rule, from outside:** going down the slope of the power that comes back to someone who stands outside and sends waves in.
- **Tie:** what turns an electron's forward half into its backward half; its weight. **Filled sea:** the filled levels of waves that exclude each other. It counts with a minus.

## 3. The answer by head, before any script

**(a) For light that is sent in the two rules are not the same.** With fixed walls and seams, continuity settles what comes back and nothing is left to choose. If they are free to give, least action pushes the ohms by $w_m-w_e$. On a ripple of the ohms with wave number $q$, in a running wave of wave number $k$, that comes to

$$\text{push}=w\,s\,\frac{q^2}{q^2-4k^2}.$$

A ripple finer than half a wave is made to grow. A coarser one is ironed out. A flashlight's waves are far coarser than a voxel, so light that is sent in deepens a mismatch from voxel to voxel. *Published:* a strongly pumped glass fiber builds its own mirror in this way (stimulated Brillouin scattering).

**(b) For the hum they are the same, or nearly.** The hum has every wave down to the voxel's own, so nearly all of it is finer than the ripple. Added up, it irons out. In the hopping picture the net's rates are the levels of a table with entries $1/\sqrt{CL}$, and the sum of the sizes of the levels of a table is a convex function of its entries. So with the steady counter-pull **no uneven net has less hum than the even one.** On a chain a ripple costs, for each cell,

$$\frac{\hbar\omega_0}{\pi}\,\frac{\sin^2(q/4)}{\cos(q/4)}\,\ln\cot\frac q8\;\langle s^2\rangle ,$$

and one sharp step costs $\tfrac14\hbar\omega_0\,\Gamma^2$: *a quarter of a quantum at the voxel's own rate, times the share it sends back.* So the books' sentence comes out as a statement about the noise and not about the light that carries signals.

**(c) This turns round a line of section 9HG.** The pull toward a step, 0.110, was worked for ideal pieces of line that carry waves of any rate, and the step's own cost was left out. If waves stop at the voxel's own rate, a pair of pieces of $M$ cells costs $(M/2-0.110)\,\Gamma^2$ in the same unit. The 0.110 is there, but the step's own cost is larger.

**(d) For an electron's wave it is the other way round.** The same table of levels, filled as a sea, counts with a minus and twice. So what costs the hum gives the sea energy. A reflection between the two halves of an electron's wave is its weight. Least energy trims it away for light and builds it up for an electron.

**(e) The hum trims, but softly over long ways.** Its cost goes as the slope of the ohms squared, not as their value. So it does not pick 377, and over the size of a planet it has next to no grip.

## 4. The lines, fixed now

*Light that is sent in*

- Q2500: "least action does not choose: at a step like that from air to glass 3.9 to 4.1 per cent of the power comes back, with a quarter-wave coat under 0.01 per cent, and the action is equally stationary in both, to rounding"
- Q2501: "light's push on the ohms is the slope of the phase of what comes out and not of the power that comes back: for 50 rough pieces of 20 cells it equals power over rate times that slope to 1 part in 1e6, and in at least 45 of the 50 it pushes the mismatch up"
- Q2502: "a ripple of the ohms shifts the rate of a running wave by minus half the mean square of s times q^2/(q^2-4k^2): on a ring of 1,200 cells this holds to 3 per cent for eight ripples from q = k/2 to q = 5k, so ripples finer than half a wave are made to grow and coarser ones are ironed out"
- Q2503: "a rough line without loss whose ohms can give does not settle to less reflection under least action alone: a long pulse with an energy density of 1 per cent of the ohms' own spring comes back at least ten times as strongly as from the same line held still, one of 1e-5 of it comes back as strongly to 10 per cent, and energy in, stored and out close to 1 part in 1e5"
- Q2504: "the known vacuum gives the same way: light's push on the ohms meets a spring of 7.4 to 7.6e28 J/m3 (Euler and Heisenberg), so even two beams of 1e23 W/cm2 shift them by less than 1 part in 1e9, and that shift is one of the two parts of the scattering of light by light, which has been seen: more reflection, not less"

*The vacuum's own hum*

- Q2505: "a ripple of the ohms at fixed delays costs hum as in section 3b, to 1 per cent at every q tried on a ring of 240 cells; and with the steady counter-pull none of 300 uneven chains has less than the even one"
- Q2506: "one sharp step costs 0.250 hbar omega_0 Gamma^2 to 2 per cent for Gamma up to 0.1; in a row of pieces of M = 1, 2, 4, 8 and 16 cells a pair of pieces costs (M/2 - 0.110) Gamma^2 hbar over the time a piece takes, to 0.02"
- Q2507: "where each cell's delay is held, the hum shares it out evenly: on a chain whose delays rise by 20 per cent in a broad hump and whose ohms start uneven by 10 per cent, least hum ends with walls and seams both up by the same share to 2 per cent of the hump, and the ohms even to a thirtieth of where they began; but where only the walls carry a load and the delay is free, the seams go the other way, by 0.97 to 1.00 of a load 40 cells long"
- Q2508: "on the foam of voxels with 14 walls the same: with the steady counter-pull none of 200 uneven sets of walls and seams has less hum than the even one; a search downhill from an uneven start ends with walls of a kind alike and seams alike to 1 part in 1e4; and a slow ripple of the ohms costs half kappa times the slope squared, with kappa between 0.03 and 0.6 hbar c over the voxel's width squared"
- Q2509: "that is far too weak near a body: if light's hum were all that holds the ohms over long ways, the Sun would shift them at the Earth by more than 1e15 times what clocks allow for voxels 3.5e-29 m wide, and by more than 1e3 times for voxels of the Planck length"

*The rule as the books state it, put in by hand*

- Q2510: "wall by wall, with 377 ohms at both ends, a chain that starts uneven by 20 per cent goes even to 1 part in 1e6 while no cell's delay changes, to rounding: walls and seams move by equal and opposite shares; and if the walls carry a load and are held, the seams follow one to one, 0.999 to 1.001, and the delay rises by the whole load and not half of it"
- Q2511: "it does not pick 377: with nothing outside, a ring ends at the mean it started with, and two rings end at two values"
- Q2512: "it is slow: the time to even out a patch goes as its width to the power 1.95 to 2.05, so at one step for each voxel's own time a vacuum of voxels 3.5e-29 m wide has evened out nothing wider than half a meter in 13.8 billion years"
- Q2513: "from outside, over nearly all colors, 40 rough cells can be trimmed until at least 1,000 times less power comes back, and their ohms are then even to a tenth of the start while their delays keep their own pattern (correlation over 0.95); for one color 1e6 times less comes back while the ohms keep at least half of their unevenness"
- Q2514: "on the foam, a block four cells deep whose walls carry 5 per cent and are held: trimmed for waves that come straight in, the seams follow by 0.95 to 1.05; for waves at 30, 45 and 60 degrees and both polarizations by 0.8, 0 and -0.8, each to 0.1, which is (1 - tan^4)/(1 + tan^4) of the angle; so a rule that listens to all directions evens the delay as well and leaves no lens, and gravity is a lens"
- Q2515: "on the foam, one voxel whose walls and seams are up by the same share sends straight back less than 1 per cent of what it does with its walls alone, and sideways 1.8 to 2.2 times as much: a lens and no mirror"

*The electron*

- Q2516: "light trapped between two mirrors of changed ohms that send back over 99.9 per cent is let go: once the rule has trimmed the mirrors, wall by wall, under 1 per cent of it is left, and what was inside, what went out and the trimmer's work close to 1 part in 1e5"
- Q2517: "a whole charge survives: on the foam a count of +1 on one voxel and -1 on another stays to 1 part in 1e12 while every wall and seam is changed in time"
- Q2518: "the electron's weight is itself a reflection, spread thin: a line whose ohms grow e-fold every half ƛ stops waves under the rate m c^2/hbar, 2 sinh(m/2) on the chain to 1e-9; the rule makes the ohms even and the stop goes; but a filled sea gains by the same reflection exactly twice what light's hum pays for it, so least energy builds the tie up and does not trim it"
- Q2519: "an electron that is light held by changed ohms is out by its price: with the kappa of Q2508 the changed ohms cost more than 1e17 J at 3.5e-29 m, against 8.2e-14 J"

## 5. How each is worked

- **Q2500, Q2501, Q2513.** The chain between two even leads, solved exactly at each rate. The push is taken once from the fields and once from the change of the outgoing waves.
- **Q2502, Q2505 to Q2507.** The levels of closed rings.
- **Q2503.** A chain of some 10,000 cells stepped in time with a method that keeps energy; 200 of its cells have ohms that can move on a spring, with a built-in roughness of 1 per cent.
- **Q2508.** The foam of alike 14-walled voxels (Kelvin's), 7 walls and 12 seams to a voxel, walls as links between voxels and seams as the triangles of three links. Boxes of 16 voxels for the uneven sets, layers for the ripple.
- **Q2509.** A body pushes on the ohms by the electric part of its weight. As a share of its weight: $(-1.4+8.2\,Z/A+7.7\,Z(Z-1)/A^{4/3})\times10^{-4}$ (*published,* Damour and Donoghue 2010). Clocks: a change of 1/137 with the Sun's pull of $(14\pm11)\times10^{-9}$ (*published,* Lange and others 2021). With $e$ and $\hbar$ held, 1/137 and the ohms change by the same share.
- **Q2514.** A block of foam between two even half-spaces of foam, both polarizations. The seams' share is set at the point where least power comes back.
- **Q2515.** First order in the change. A wall takes the mean of its two voxels, a seam the mean of its three.
- **Q2516, Q2517.** Stepped in time, energy counted at each step.
- **Q2519.** $\tfrac12\kappa\int(\nabla s)^2$ for a slope of $2/ƛ$ through a ball of radius ƛ, *by head* $8.4\,\kappa ƛ$.

## 6. What could fail, and what each outcome would show

- **Theorems or arithmetic, could hardly fail:** Q2500, Q2504, the second half of Q2505 and the first of Q2508, Q2510, Q2511, Q2517, Q2518, and Q2519 once $\kappa$ is known.
- **Could fail:** Q2501 (the count), Q2502, **Q2503**, the closed forms of Q2505 and **Q2506**, Q2507, **the size and the sign of $\kappa$ in Q2508**, Q2509, Q2512, **Q2513, Q2514,** Q2515, Q2516.
- If Q2503 *fails,* light alone may tidy a vacuum up, and (a) is wrong. If the hum's sign in Q2505 or Q2508 *fails,* least reflection has no footing in least energy and stays a rule put in by hand. If Q2506 *fails,* section 9HG's sentence stands as it is. If Q2514 *fails* at 45 or 60 degrees, a rule for all directions could be the books' rule after all.
- **The rule passes for light** if walls and seams end up shifting together with something named that sets the shift. **It passes for the electron** only if charge, weight and whatever holds the pattern all outlast it.
- **To be reported and not tested:** what sets 377 itself; who pays for a trimming; whether the rule should be read as covering light only, which is *Grant*'s to say.

**What it cannot show.** That the vacuum has voxels. That their walls and seams can shift one by one. The hum of charged waves is left out, and it may well care about the value of the ohms. Noise near a body, strong fields and gravity's own law are not worked.

## 7. Energy ledger, as each result will have to state it

For each line: what goes in, what is stored and what comes out, and who pays for a gap. Beforehand I can name one gap. The books' rule comes with no energy of its own: it says where the ohms go, not what moves them. In a lossless medium someone has to pay for the way there and take the surplus. With the hum as the trimmer the payer has a name.

## 8. Sources

The books on `main` @ `f16a83e`, as quoted. Branch sections 9WA, 9HG, 9Z.

*Published, looked at today:*

- Push from the slope of the outgoing phase: Horodynski and others, <https://arxiv.org/pdf/1907.09956>.
- Light that makes its own mirror in a fiber (stimulated Brillouin scattering), review: Kobyakov, Sauer and Chowdhury, <https://www.doi.org/10.1364/AOP.2.000001>.
- Hum of a ball with other ohms and the same speed of light inside, positive, going as the square of the reflection: Milton and others, <https://arxiv.org/pdf/1803.00450>.
- Light scattered by light: ATLAS 2019, 8.2 standard deviations, <https://arxiv.org/abs/1904.03536>.
- Clocks: Lange and others, <https://arxiv.org/abs/2010.06620v1>. Falling weights: MICROSCOPE, <https://arxiv.org/pdf/2209.15487>. How weights depend on 1/137: Damour and Donoghue, <https://arxiv.org/pdf/1007.2792>.
- Laser light at $1.1\times10^{23}$ W/cm²: <https://www.optica.org/en-us/about/newsroom/news_releases/2021/researchers_produce_laser_pulses_with_record-break/>.

*From memory:* Euler and Heisenberg 1936; equal shares of $\varepsilon$ and $\mu$ send nothing straight back (Weston 1963; Kerker and others 1983); a line whose ohms grow evenly on a log scale has a lowest rate; a chain that buckles gains by its gap (Peierls); the trace norm of a table is convex.
