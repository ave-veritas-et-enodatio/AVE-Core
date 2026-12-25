# Can a black hole's edge be where the vacuum loses its bonds? What the edge costs, whether it sends waves back, a melted layer as a taper, and whether the inside can cool and grow. Definitions and tests

**Date:** 2026-12-25, 22:19Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Sixteen lines, Q1747 to Q1762. **None is worked by a script at this commit;** section 7 says what is known by head, from print or from closed formulas put into a calculator. Paper only: closed formulas, one wave equation on a row of voxels solved at fixed rates, one ordinary differential equation. No engine, nothing stepped in time, no file on `main` edited, no claim minted.

**Tags.** *Kind:* small waves on the vacuum next to a black hole, and what a layer there costs. *Where:* bulk along the edge, one voxel at a time across it. *How fast:* from a merger's ring-down, 250 hertz, to the light of the pictures, 230 gigahertz. *How strong:* small waves on a vacuum at large signal, since the rate at which things run falls to nought there. *Depends on our net:* hardly. Any row of voxels with a top rate does the same.
**Inputs, named as Grant's ruling asks.** Light's speed, the strength of gravity, masses and sizes as measured. **Planck's constant,** wherever a beat is named. The spacing is open. $3.5\times10^{-29}$ m, the most that four ports allow, stands beside 5 Planck lengths.
**Put in by hand:** the slowing outside a mass as measured, and gravity's two equations for a thin skin at rest (*standard*); a vacuum that runs in evenly (section 9ED).
**Working assumptions.** *Grant*: no voxel has a state of its own, only the whole vacuum has one. A loosened voxel that "keeps what it has" stays part of that one state. Voxels may flow (question 220): the coordinator's pick, not Grant's. Black holes only: spin is left out.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Identity*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, typed 21:47Z: "My gut is to say it's a phase transition. If you don't have bonds between voxels, you can't support waves. even heat is a radiated wave. So, that makes me think the interior is unstructured vacuum voxels, maybe condensed into one blob, where the interior might "cool" and start nucleating". And 22:05Z: "through a phase transition sandwich, such as solid vacuum, black hole, solid vacuum interior, the melted/phase between outside universe and inside universe would be an impedance taper/smoothing filter right?" And 22:03Z, of who pays for growth: "exterior strain on the black hole we are nucleating from?"

The coordinator asks, in this order: is a fixed cost for each voxel of the edge right, and does it do more than restate the area law; does a melting layer take a wave up or send it back, and how gradual must the loss of bonds be; what does heat do to the ledger; do the missing echoes set a limit; and last, can the inside cool and grow, and could our own space be such an inside.

## 2. Words, defined

- **Rate, $N$.** How fast things run at a place, against far away. Next to an edge at rest it falls in step with the distance left $l$: $N=l/2R$. **Edge:** where the drift inward meets light's own speed, so that nothing gets out. For a vacuum at rest that is where the rate is nought. $R=2GM/c^2$.
- **Row.** Voxels in a line toward the hole. Each answers at its own rate $a$, each bond pulls with a strength $b$. In whole vacuum near the edge $a=b=y$, with $y$ the distance in voxels from the place where the rate would be nought, in units of the edge's own rate $c/2R$. The speed of a wave is $\sqrt{ab}$ voxels, the row's impedance $\sqrt{b/a}$, in units of light's 377 ohms.
- **Alike and alone.** *Alike:* $a$ and $b$ fall together, in a foam the walls and the seams. The speed falls, 377 ohms stay. That is how gravity slows things. *Alone:* only the bonds weaken. Then the impedance falls too.
- **Break,** at $y_b$: where bonds go. **Cut:** a bond is let go at once, and the voxel keeps what it has. **Fade over $w$ voxels:** they go smoothly within $w$. **One blob:** a voxel that gets there is taken into one stuff that has one value for all, as metal has one potential.
- **Drift, $y_e$:** voxels run in, $y_e$ of them in one unit of the edge's own time. In whole vacuum the edge then lies at $y=y_e$.
- **Measure, $\mu$:** a wave's rate over the edge's own rate, 0.632 for the ring-down of the loudest merger. One wave there is 9.9 times the distance left. **Return:** the share of the power that comes back. **Limit:** 0.35 per cent (section 9EC).
- **Beat:** $\hbar c/s$, 903 J at $3.5\times10^{-29}$ m.

## 3. By head, before the lines were fixed

1. **The estimate is sound as a sum, but it is not a cost of bonds.** It holds for whatever is at the edge, as a law of 1973 says: energy brought to the edge makes it grow. Counted voxel by voxel it comes out half as large as counted all at once.
2. **A real skin with a price for each voxel would not do it.** Such a skin pulls, as soap film does. A thing that stands at the edge has to push along the edge, and hard.
3. **At rest, a loss of bonds is an end of the line.** Whatever its shape, a wave has nowhere to go and comes back. That gradualness helps is true of impedance. A speed that falls at 377 ohms sends nothing back at any length.
4. **Running in is what takes a wave up.** At a cut that stands still while voxels run through it, the line loses its last voxels one by one, and each takes along what it holds. That looks from outside like a resistor of $y_e/y_b$ times 377 ohms, with no heat.
5. **One blob is another matter.** One value for all is a short circuit. Nothing is carried along, so a wave comes back in full unless that happens behind the edge.
6. So the loss of bonds would have to lie behind the edge, or just at it with a fast drift. What makes a hole black is then the running in and not the loss of bonds.

## 4. Limits and facts, looked up today except as marked

| | what | value |
|---|---|---|
| L1 | what may come back after a merger, a share that does not depend on the rate, 12 to 300 ms later | under 0.059 of the height, 0.35 per cent of the power; places from $10^{-41}$ to $10^{-1}$ $GM/c^2$ from the edge; a share that falls with the rate was not tested |
| L2 | a hot skin in balance, by a published argument | sends back $e^{-2\pi\mu}$ of the power (Oshita, Wang and Afshordi) |
| L3 | our galaxy's hole at its faintest in the infrared | $1.66\pm0.18$ thousandths of a jansky at 2.1 µm; a surface gives at most 0.3 per cent of what falls in |
| L4 | things at rest whose pushes are at most $\Omega$ times their energy | $2GM/Rc^2\le1-1/(1+2\Omega)^2$ (Andréasson) |
| L5 | the least step in a hole's area | $8\pi$ Planck areas, whatever the hole (Bekenstein 1973, as told by a later paper) |
| L6 | the edge as a change of phase of the vacuum, sound's speed falling to nought there | Chapline, Hohlfeld, Laughlin and Santiago; about 1/8 of fast sound comes back, strongly slowed |
| L7 | a skin round an inside of constant pull | carries $c^4/8\pi GR$ a meter as seen from afar; area "is not entropy" there (Mazur and Mottola) |
| L8 | phases of a vacuum side by side | "must have the same chemical potentials", "also have the same pressure", and "all of these vacua have zero energy density" (Volovik) |
| L9 | a line of coils and capacitors with a moving front | has an edge where the front's speed meets the wave's, with a heat of $\hbar/2\pi k_B$ times the slope of the speed there (Schützhold and Unruh) |
| L10 | a boundary of solid and liquid helium that melts and freezes fast | "a spectacular decrease in sound transmission" (Castaing and Nozières) |
| L11 | growth, the same in all directions | to $4.7\times10^{-11}$ for one kind of unevenness, $1.0\times10^{-6}$ for the least well known (Saadeh and others) |
| L12 | masses of holes used | 9.62, $4.30\times10^6$ and $6.5\times10^9$ suns (section 9ED) |

## 5. What would count as what

Fixed beforehand.

- **The estimate of the edge's cost does more than restate the area law** if anything in Q1747 or Q1748 depends on the make of the edge. If not, it restates it.
- **Grant's edge as a loss of bonds stands at rest** if some way of losing them in Q1750 keeps the return under 0.35 per cent with nothing behind. **It stands with the vacuum running in** if Q1753 or Q1755 holds.
- **Whether loose voxels stay apart or run together matters** if Q1753 and Q1754 both hold. Then it is a condition on Grant's picture and no matter of taste.
- **The taper works as a taper** if Q1751 holds. It makes a hole black only if one direction differs from the other.
- **The inside may cool and grow** if Q1761 leaves room for it. **Strain from outside may pay for our growth** if Q1762 fails.

## 6. The lines, fixed before any is worked

**What the edge costs**

- Q1747: "a fixed cost for each voxel of the edge, at a fixed distance l from where the rate stops, does give a mass that grows as the radius: s^2 c^4/(4 pi G l) a voxel if all are counted at once, and half of that if they are added one by one; at one beat and l = s that asks for voxels 3.54 and 5.01 Planck lengths apart; the half is the energy that has to be brought to the edge for each new voxel of it, by gravity's two equations for a skin, to 1 part in 1e6, for every make of edge alike"
- Q1748: "a skin that stands there and costs the same for each voxel can not be what weighs: it pulls along itself, and its weight from afar is minus its cost; what has to stand there is a push along the skin of c^4/(8 pi G l), for 9.62 suns and one voxel of 3.5e-29 m 4e32 times the skin's energy, and gravity lets a skin there hold at most 5e-22 of a beat a voxel, 6e-39 at 5 Planck lengths"
- Q1749: "a cost through the volume grows as the cube of the radius and has to be under 8.5e-55 of a beat a voxel for 9.62 suns and 1.9e-72 for M87*'s hole at 3.5e-29 m; a stuff with a cost of its own makes holes of one size only; two phases side by side with the same push and voxels free to pass have that balance by themselves, but a skin between them that costs one beat a voxel would spoil it by 1e20 to 1e22 for 9.62 suns"

**The mirror, and the taper**

- Q1750: "at rest and without loss, with nothing behind, every way of losing bonds is a mirror: cut at once, faded over 2, 8 or 32 voxels, alike or alone, or run together into one; all of a wave comes back, to 1e-9, at measures from 0.3 to 30"
- Q1751: "with solid vacuum behind it a melt at rest lets waves through, the same both ways: if walls and seams fade alike, a melt 1 to 32 voxels deep sends back under 0.35 per cent as long as its slowest voxel runs at over 30 times the wave's rate; if the bonds alone fade to a share e over n voxels it sends back X^2/(1+X^2) with X = mu n (1/e - 1)/(2 y_b), to 10 per cent; with no bond left nothing passes, however thin it is"
- Q1752: "where the bonds weaken alone, halvings of the distance count and not voxels: for a ring-down's wave, at rest and with no end to the fade, the return passes 0.35 per cent when they lose more than 15 to 25 per cent of their strength at each halving; in a vacuum that runs in, a sudden loss may have taken at most 0.21 of the strength by the place where the drift meets the wave's speed"
- Q1753: "in a vacuum that runs in, a cut after which each voxel keeps what it has is a resistor without heat: it sends back ((y_b - y_e)/(y_b + y_e))^2, to 10 per cent of itself at drifts up to 0.7 of the wave's speed at the break and never more than that at higher ones, at y_b from 10 to 40 and measures up to y_b/20; so the limit asks for a drift of at least 0.889 of that speed"
- Q1754: "voxels that run together into one blob are a mirror however fast the vacuum runs in, as long as that happens outside the edge: at y_b from 10 to 40 and the ring-down's measure 0.9 to 1.1 of the count comes back at drifts up to 0.8 of the wave's speed at the break, and under 0.35 per cent from 1.05 on"
- Q1755: "where walls and seams fade alike in a vacuum that runs in, 1 to 10 voxels are gradual enough, at a drift of half the wave's speed, for breaks from 10 to 1e13 voxels out: all that comes back, at whatever rate, is under 0.35 per cent at the ring-down's measure"

**Energy, glow and heat**

- Q1756: "by the voxels' own clocks, what does not come back from a cut goes in as motion of the loosened voxels: the bonds hold under 1 per cent of it when they are let go, at y_b of 10 or more, measures up to 1 and drifts up to 0.9 of the wave's speed, and 45 to 55 per cent once the cut lies well behind the edge; what comes in, goes back, runs in and is given up to the slowing closes to 1 part in 1000"
- Q1757: "a loss of bonds that reaches out to the edge glows: with walls and seams fading alike the row gives off what a hot body does at hbar/(2 pi k_B) times the slope with which the wave's speed falls there, to 20 per cent; our galaxy's hole is under 1,400 K, so a loss at a rate N_b has to be spread over at least 7e21 N_b voxels of 3.5e-29 m"
- Q1758: "the light of the pictures goes in at our galaxy's hole, so the place where a voxel's rate would stop lies at least 1.9e13 voxels behind the edge, 0.7e-15 m at 3.5e-29 m; at that slowest drain, loosening a voxel at the edge may cost at most 1e-32 to 1e-30 of a beat, or the hole would have paid with all of its mass within ten billion years"
- Q1759: "a melt at rest can not be where the energy of what fell in stays: gravity lets a skin at rate N keep at most 2N of the hole's energy, 1.2e-33 for 9.62 suns one voxel of 3.5e-29 m from the edge, and one beat for each voxel of one layer is 2e21 times what it lets stand there"
- Q1760: "what the missing echoes ask is an impedance of 335 to 424 ohms where the drift meets the wave's speed, and nothing of what lies further in; and a melt at rest with solid vacuum behind it that runs over 250 times slower than ours would answer the loudest merger later than anybody has listened"

**The inside, last**

- Q1761: "of its own time a hole's inside has at most 15.5 microseconds for each sun of mass; stuff that falls freely is spread out until three quarters of the edge's radius and squeezed from there on, and voxels that keep their size do neither; new structure needs loose voxels that are worse off than bonded ones, and with the balance of Q1749 and one beat for each voxel of the skin a seed would have to be over 1e21 times as large as the hole, so it can only grow if the bonds are lost behind the edge"
- Q1762: "strain from outside does not pay for our growth: one room of radius c/H asks for 3.7e52 watts, a hole whose radius grows steadily and no faster than light takes in at most 1.8e52, and what we can see is 30 to 36 such rooms; light's noise in the new voxels would ask for 1e98 to 1e99 times more again at 3.5e-29 m; and the plain inside of a hole grows along one direction while it shrinks across, where our growth is alike to 1 part in 1e6 or better"

## 7. Known or expected by head before this note was fixed

- **Closed formulas, had from a calculator beforehand:** all numbers in Q1747, Q1748, Q1749, Q1757 (the limits on heat and spread), Q1758, Q1759, Q1760 and Q1762. These can hardly fail. Q1750 is what "without loss" means.
- **By head for waves that are long against a voxel:** the formulas in Q1751 to Q1754. A row that all moves alike has no stretched bond and stays so when it is cut, so a cut end is a free end also when it moves. For the fade without end in Q1752 the answer is a ratio of two Hankel functions, and 19 per cent for each halving.
- **So the risk lies in** what single voxels do: Q1753 and Q1754 near the wave's own speed, the number of voxels in Q1755, the shares in Q1756, and the heat in Q1757.
- **Print that says the same.** The first law is *Bardeen, Carter and Hawking*'s, the edge as a flow *Unruh*'s, the heat of a moving front on a line *Schützhold and Unruh*'s. Mine are the loss of bonds as a load, the difference between loose voxels and one blob, and the figures on voxels.

## 8. How each is worked

- **Skins:** $\sigma=\frac{c^4}{4\pi GR}(1-N)$ and $p=\frac{c^4}{8\pi GR}\left(\frac{1-GM/Rc^2}{N}-1\right)$ for a skin at rest round an empty inside, *standard*; differentiated with high precision for Q1747. For a skin that costs $\gamma$ a square meter, $p=-\gamma$, and its weight from afar is $(\sigma+2p)N$.
- **The row at rest:** $-\mu^2F_j/a_j=b_{j+1/2}(F_{j+1}-F_j)-b_{j-1/2}(F_j-F_{j-1})$, voxel by voxel, matched far out to $y^{\mp i\mu}$ as whole vacuum on voxels carries it, and in the sandwich to an endless even row behind.
- **The row in a vacuum that runs in:** as in section 9ED, $D=-i\mu-y_e\,d/dy$, now with any $a(y)$ and $b(y)$, solved at once on a grid, and sorted far out into waves of each rate. The blob: the value beyond the break is nought. Checked by the count that is kept, by a finer grid, and against section 9ED for an unbroken row.
- **Fades longer than a row can hold:** the same in the limit of many voxels, integrated outward from the place where the drift meets the wave's speed.
- **The heat in Q1757:** the share of the count that comes back at rates of the other sign, against $1/(e^{2\pi\nu/\kappa}-1)$, with $\kappa$ the slope at the place where the drift meets the speed.
- **Q1761:** the inside in its own steady form, *standard*: a room of free parcels goes as $r^2\sqrt{R/r-1}$.

## 9. Energy ledger, to be filled in

For a wave that meets a cut, a fade and a blob, at rest and running in; for the bonds that are lost; for heat in a melt; for the vacuum that runs in; for new voxels in our own space: what goes in, what is stored, what comes out, and what pays for any gap.

## 10. What it can not show

That there are voxels, or that bonds are lost anywhere. What loosens a bond. What drives the vacuum in. Whether a foam loses its walls and its seams alike. Anything about the inside that could be seen from here.

## 11. Sources

- `research/2026-12-24_a-melted-skin-does-not-keep-a-black-hole-black-by-itself-a-medium-that-stands-still-loses-nothing-and-is-in-good-order-is-a-mirror-and-one-of-the-three-has-to-give_result.md` and `research/2026-12-24_running-in-need-not-cost-the-medium-a-voxel-it-can-stand-still-round-stars-and-drain-only-into-black-holes-one-voxel-for-each-swing-of-the-wave-a-stream-into-every-mass-is-out-and-near-a-hole-it-gives-at-next-to-no-load_result.md`, with their scripts in `working-scripts/melted_skin/` and `working-scripts/running_in/`; sections 9EA to 9EE and 9WA to 9WC of the living document.
- *Published,* read today through a page reader: the search for echoes, <https://arxiv.org/pdf/2610.12429>. Oshita, Wang and Afshordi, <https://ar5iv.labs.arxiv.org/html/1905.00464>. Broderick, Loeb and Narayan, <https://ar5iv.labs.arxiv.org/html/0903.1105>. Andréasson, <https://arxiv.org/abs/gr-qc/0702137>. The least step in area, <https://arxiv.org/pdf/1308.2550>. Chapline and others, <https://ar5iv.labs.arxiv.org/html/gr-qc/0012094>. Mazur and Mottola, <https://ar5iv.arxiv.org/html/1501.03806>. Volovik, <https://ar5iv.arxiv.org/html/hep-ph/0309144>. Schützhold and Unruh, <https://ar5iv.arxiv.org/html/quant-ph/0408145>. Castaing and Nozières, <https://jphys.journaldephysique.org/10.1051/jphys:01980004107070100> (*abstract only*). Saadeh and others, <https://arxiv.org/abs/1605.07178>. Frozen stars, a rival picture with an inside of taut strings, <https://ar5iv.labs.arxiv.org/html/2404.15985>.
- *From memory:* the skin's two equations (Israel), the first law, Unruh's flow, the inside's steady form.

**Nothing here is a ruling.**
