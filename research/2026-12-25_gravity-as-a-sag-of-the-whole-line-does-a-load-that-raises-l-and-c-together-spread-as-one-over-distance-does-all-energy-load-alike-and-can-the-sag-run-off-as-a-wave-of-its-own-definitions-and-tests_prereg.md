# Gravity as a sag of the whole line. Does a load that raises L and C together spread as one over distance, does all energy load alike, and can the sag run off as a wave of its own? Definitions and tests

**Date:** 2026-12-25, 17:45Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Seventeen lines, Q1700 to Q1716. **None is worked by a script at this commit;** section 8 says what is known by head or from print, and that is a good deal. Paper only: rest states of fixed nets, sums over light's waves, one ordinary differential equation for a star at rest, closed formulas. No engine, nothing stepped in time, no file on `main` edited, no claim minted. No black holes: *Grant* stopped that work today.

**Tags.** *Kind:* the rate at which a place runs. *Where:* bulk, far from any pattern, and what a pattern does to it. *How fast:* at rest, but for Q1713 to Q1715. *How strong:* small signal. The sag is $2\times10^{-6}$ at the Sun's edge. Only the stars of Q1711 are deep. *Depends on our net:* the numbers in Q1700 to Q1703 and Q1716 are for four ports. Nothing else does.
**Inputs, named as Grant's ruling asks.** **Planck's constant** (Q1700, Q1701 and Q1716, and wherever whole counts are used). Light's speed. **The strength of gravity: it is put in and not found.** The measured 1/137, the electron's weight, and the measured limits of section 7.
**Working assumption** (*Grant*, 2026-12-25): no voxel has a state of its own, only the whole vacuum has one. It is needed in Q1700 and Q1701, where waves of the whole vacuum pass a sag on. With a state of its own on each voxel they would pass on nothing.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *By head*: worked without a script. *Identity*: could hardly have failed.

---

## 1. What is asked, and by whom

*Grant*, 16:14Z: "Charge is differential, gravity is common mode, makes perfect sense. So gravity differences between different regions of space could come down to a common mode shift, which excess background waves could cause, right? But not from interference, from loading the transmission line."

*Grant*, 16:15Z: "if gravity is the common mode, then that's what is being distributed through all of the LC couplings between voxels, right? And why it would be so weakly projected. That number of links or connections to voxels that it's diluted through as you go out from the center exponentially climbs."

The coordinator offered a lane on paper, and *Grant* said "yes" at 17:19Z. At 17:23Z *Grant* said yes to a standing rule: **every result states its energy in, stored and out, and says what pays for a gap.**

## 2. A name

"Common mode" is taken on this branch. On a voxel's four ports it is the charge (section 9JA). So gravity's common mode is called **the sag** here, as in the sag of a supply under load.

- **The sag $u$ at a place:** the share by which everything there runs slow. It has no unit. The measured one is $u=GM/(rc^2)$: $7.0\times10^{-10}$ at the ground, $2.1\times10^{-6}$ at the Sun's edge.
- **The pace of a voxel:** the rate at which its parts run, $e^{-u}$ of the rate far away.
- **Why L and C together:** the energy on a contact goes as $1/C$ and the energy in a ring as $1/L$. If both rise by one share, both energies fall by it, and so does every beat. *Raising L and C together is the same thing as slowing the place down.* The ohms go as $\sqrt{L/C}$ and stay. The books on `main` have the same split and call it symmetric scaling (`manuscript/ave-kb/CLAUDE.md:84`).
- **The spring:** what ties the paces of two touching voxels. It costs $\tfrac{k}{2}(u_i-u_j)^2$.
- **The level spring:** what would hold one voxel's own pace to a set level, at a cost $\tfrac{\kappa_0}{2}u_i^2$.
- **The store:** energy that sits in a sag because it is changing, as in a coil in the supply rail. With a store the sag can ring.
- **The load:** the energy that is on a voxel, of whatever kind.

## 3. What is measured

| | what | how well |
|---|---|---|
| M1 | clocks slow by $u$ | parts in $10^5$ (*standard*, not looked up today) |
| M2 | light slows by $2u$ | $2.3\times10^{-5}$ |
| M3 | 1/137 stays, so the ohms stay | $3.6\times10^{-8}$ of $u$ |
| M4 | all stuffs fall alike | $7\times10^{-15}$ |
| M5 | a body's own sag falls like the rest of it | $2\times10^{-6}$ of the whole, for a neutron star, some tenth of whose weight it is |
| M6 | the pull goes as one over distance squared | from $5\times10^{-5}$ m to beyond the planets |
| M7 | a pair of neutron stars loses energy as the standard theory says | $1.3\times10^{-4}$ |
| M8 | no rest frame shows in gravity | $4\times10^{-5}$ and $1.6\times10^{-9}$ (the two numbers called $\alpha_1$, $\alpha_2$) |

## 4. The port laws

A port law says how each part of a voxel follows the sag. Contact capacitor $\propto e^{au}$, ring coil $\propto e^{bu}$, a step of any wave slowed by $hu$, a rest rate (an electron's own beat) by $wu$, and $gu$ more voxels for each far meter. A far meter is one laid out by the regular count far away. Then light is slowed by $(a+b)/2+g$ and 1/137 follows as $(b-a)/2$.

| | a | b | h | w | g | in words |
|---|---|---|---|---|---|---|
| **C only** | 1 | 0 | | | 0 | the load goes on the capacitors alone |
| **A** | 1 | 1 | 1 | 1 | 0 | one pace for every part; the voxels stay where they are |
| **B** | 1 | 1 | 1 | 1 | 1 | one pace for every part, and more voxels near a load |
| **C** | 2 | 2 | 2 | 1 | 0 | voxels stay; steps slow twice as much as rest rates, so an electron spans fewer voxels and all rulers shrink |

**How the sag spreads is a second choice:** by nothing; by the vacuum's own waves; by waves that a mass sends out; by the spring; by the spring and a level spring. **Whether it has a store is a third.**

**The static law, for A and B** (*mine* in this form; *published* for A by Einstein, 1912, and for B with a store by Ni, 1972, and Watt and Misner, 1999). With $\gamma$ the voxels added, 0 or 1, and $\rho$ the energy a local ruler finds,

$$E=\frac F2\int e^{qu}(\nabla u)^2+\int\rho\,e^{(3\gamma-1)u},\qquad F=\frac{c^4}{4\pi G}=9.63\times10^{42}\ \text{N}.$$

$F$ is the spring for a smooth sag, $k=\tfrac{4}{\sqrt3}Fd$ on four ports. $q$ says how the spring itself follows the sag. If it is one of the voxel's own parts, it slows with them and thins out with them, and $q=\gamma-1$.

## 5. What would count as what

Fixed beforehand.

- **The lane's own rule for the simplest law** (law A, from the framings page): it fails if only half the slowing comes out, if the sag runs off as its own wave, or if light and the electron are slowed by different shares.
- **Gravity is a common mode of the line, at rest and in motion,** if one port law gives all of M1 to M8 with everything that is put in named.
- **At rest only,** if one gives M1 to M6 and misses M5 for a moving body, or M8.
- **It is no common mode of the line** if none gives M1 to M6.
- **Waves as the load** (*Grant*'s 16:14Z idea, taken at its word) fall if Q1700, Q1701 and Q1704 all hold. **A load spread by the couplings** (*Grant*'s 16:15Z idea) stands if Q1702 holds.

## 6. The lines, fixed before any is worked

**How far a sag reaches**

- Q1700: "the vacuum's own light waves do pass a sag on, but only as a feeble pull that dies off fast: two voxels whose L and C are both up by u attract by 0.038 hbar c/d times u squared at one step, to 15 per cent, carried back along the law from where it is smooth, and the pull's energy falls as distance to the power -7.0, give or take 0.5, between 5 and 12 steps on the four-port net"
- Q1701: "and they can not be the spring: whatever the waves, their own energy is highest when all voxels keep one pace, so what they add to the spring is never of the needed sign; for light on the four-port net, each contact at the mean pace of its two voxels and each ring at that of its six, it is between 0 and 0.2 hbar c/d the wrong way"
- Q1702: "a spring between paces that counts only differences gives one over distance: on the four-port net the sag at a load q is 0.448 q/k, 0.198 at the next voxel, and 0.184 q/k times d/r far out, within 1 per cent from the sixth step on, because the voxels at n steps climb as the square, 4, 12, 24, 42, 64, 92; if they climbed exponentially, as on a net with no closed rings, the sag would fall to a third at every step"
- Q1703: "a level spring cuts the reach to d times the root of 2k/(3 kappa0), so the planets allow it less than 1e-90 of k at a spacing of 3.5e-29 m: the pace can have no level of its own"
- Q1704: "waves that a mass sends out can not carry the sag: running free they thin as one over distance squared; scattered at every step they do give one over distance, but the 52 micrometer test asks for steps under 1e-4 m and a cloud that keeps up with the Earth as far as the Moon for steps over 1e5 m, a clash of more than 1e9"

**Does all energy load alike?**

- Q1705: "with one pace for all parts the pull on a voxel's pace is the energy that sits on it, whatever its kind: a light wave, the field between two charges, a kept flux, a wave with a rest rate, each to 1e-8 on a small uneven block; with the load on the capacitors alone the same four weigh 1/2, 1, 0 and 0 of their energy"
- Q1706: "L and C must follow the load alike to 149 dB by clocks and to between 225 and 235 dB by falling bodies"
- Q1707: "law A gives half: light at the Sun's edge is bent by 0.875 and not 1.75 seconds of arc, more than 1e4 times the uncertainty off, and Mercury's orbit turns by 17.9 and not 43 seconds a century"
- Q1708: "law C gives the whole, and pays with 1/137: an electron that spans fewer voxels has fewer octaves over which light's line is loaded, so 1/137 shifts by 0.004 to 0.03 of u, 1e5 to 1e6 times what clocks allow, unless the loads above the weak scale cancel"
- Q1709: "law B gives the whole with one pace for all, and asks for 3u more voxels in each far cubic meter; around an Earth that moves at 370 km/s they would have to come and go at 1e-10 a second, 1e7 to 1e8 times faster than space adds voxels, so they can not be new ones"

**The energy ledger, the sag's own energy included**

- Q1710: "two loads brought together on the four-port net: their own energies fall by two parts, one goes into the sag and one comes out, at every distance and to 1e-9; so what a falling body gains is paid by the rest energies"
- Q1711: "the sag's own energy loads too, by just its own amount, if and only if the spring is one of the voxel's own parts: for three stars at rest, in laws A and B, the sag far away gives the star's whole energy to 1e-6; with a spring that does not slow with the voxel it misses by exactly the energy of the own sag"

**In motion**

- Q1712: "in motion the ledger does not close with a sag alone: a body's own sag would be 22/3 of its energy too hard to push, or 8 if the sag runs at light's speed; the Moon and the Earth would then fall unlike by 3e-9, 3e4 to 1e5 times what is allowed, a neutron star and a white dwarf by 1e5 to 1e6 times, and alpha1 would be -8, 1e5 to 1e6 times too much"

**Can the sag run off by itself?**

- Q1713: "a sag with a store that lets it run at light's speed would carry off 1/6 of what the standard theory's waves do from a pair of stars on a round path, 1e3 times what the double pulsar leaves room for; it may run if it is faster than 4.0 to 4.4 c, so if its store is under 5 to 6.5 per cent of light's"
- Q1714: "it does not run at all if the pace has no store and no spring of its own, and only holds a balance at each voxel, energy there equal to F times the angle missing there: counted in long waves the medium then has no third wave, whatever a swelling in motion costs; with a spring of the pace's own and a cost of swelling other than the standard theory's it has exactly one"
- Q1715: "that one rule gives both halves at once: at rest and for a small sag the stretch equals the slowing, both fall as one over distance, and what is left when the stretch is worked out is law B with q = 0"

**How strong**

- Q1716: "the spring gravity asks for is 0.184 times (d over the Planck length) squared, in units of hbar c/d: an ordinary part of the voxel, 0.18, at the Planck length and 9e11 at 3.5e-29 m; dilution over the links is not what makes gravity weak, since a charge is diluted over the same links"

## 7. Limits used

All looked up today, except as marked. 1/137 against the Sun's field: $(c^2/\alpha)\,d\alpha/d\Phi=14(11)\times10^{-9}$ (Lange and others, 2021); I use the value plus twice its error. Titanium and platinum: $[-1.5\pm2.3\pm1.5]\times10^{-15}$ (MICROSCOPE, 2022). Light's delay at the Sun: $\gamma=1+(2.1\pm2.3)\times10^{-5}$ (Cassini, 2003). Earth and Moon: $(-2.1\pm2.4)\times10^{-14}$ (Biskupek and others, 2021). A neutron star and a white dwarf in the field of a second one: $(0.5\pm1.8)\times10^{-6}$ at 95 in 100 (Voisin and others, 2020). The double pulsar: $1.3\times10^{-4}$ at 95 in 100 (Kramer and others, 2021). $\alpha_1=-0.4^{+3.7}_{-3.1}\times10^{-5}$ and $|\alpha_2|<1.6\times10^{-9}$, 95 in 100, both for neutron stars (Shao and Wex, 2012; Shao and others, 2013). Range of the pull: over $3.93\times10^{13}$ km, 90 in 100 (Bernus and others, 2020). The pull at $5.2\times10^{-5}$ m (Lee and others, 2020). Shares of a nucleus's weight that go with 1/137: 1.9 and 3.9 parts in 1,000 for titanium and platinum (*from memory*, Damour and Donoghue's formula). Own sag's share of the weight: $4.6\times10^{-10}$ for the Earth, $0.2\times10^{-10}$ for the Moon (Will, 2014).

## 8. Known or expected by head, or from print, before this note was fixed

I have worked nearly all of this by head, so it is said in full.

- **Q1702, Q1703, Q1705, Q1706, Q1710 and Q1716** are identities or arithmetic. That a sum of differences gives one over distance is Gauss's law, and was found on the three-port net on 2026-12-23. That the count of voxels at $n$ steps on the diamond net is $\lfloor5n^2/2\rfloor+2$ is known.
- **Q1700.** Two places with C alone up attract as $1/r^7$ (*published*, Casimir and Polder, 1948); with C and L up, by Feinberg and Sucher's formula, by 32 in place of 23. The figure 0.038 is that formula with a voxel's room for the size of each place. That it holds on the net I have not worked.
- **Q1701.** That a ground energy is never bent upward when the rates in it are changed is a textbook theorem. The size on the net I have not worked. It may be zero.
- **Q1704** is an estimate by head.
- **Q1707.** *Published:* it is Einstein's own law of 1911 and 1912, with its famous half. Half was also found here on 2026-12-23 for spacing alone.
- **Q1708** uses section 9TA. *By head:* 0.0043 with the known particles only, 0.029 with three pairs of families.
- **Q1711.** *By head:* the sag far away gives $E+(\gamma-q-1)\,E_{\text{sag}}$. *Published* for $\gamma=0$: that the sag's own energy loads is what Einstein corrected in March 1912.
- **Q1712.** *Published* for the law with a store: Watt and Misner say that it fails against experiments on the Earth's turning. The 22/3 I have by head in two ways, by the standard list of parameters and by adding up the pushes in a body.
- **Q1713** *by head*: 16/15 against 32/5. Ibison (2003) finds 2/3 and not 1/6 for Dicke's theory, which has the same law. I do not see where his number comes from. Either is ruled out.
- **Q1714 and Q1715** are *standard*: it is how the standard theory is built. Section 9EE put in the same rule, "no angle is missing where there is no mass", and found the two sideways waves and no third.

**So the risk lies in Q1700 and Q1701 on the net, in the star sums of Q1711, and in whether the 22/3 survives a sum done anew.** The rest is worth having in one place, because each answers one of *Grant*'s questions.

## 9. Not asked here

Whether an even level weighs: the vacuum's own energy loads every voxel by the law above, and an endless even load has no rest state. That is lane B of the framings page. What pays for new voxels. What the drag of a moving load is made of. Why gravity has the strength it has. Black holes. Anything about the inside of a voxel.

## 10. Energy ledger to be filled in

For each case: what goes in, what is stored and where, what comes out, and who pays. (a) A load brought from far. (b) A star with its own sag. (c) Light in a box. (d) A pair of stars with and without a store in the sag. (e) A mass that sends out waves.
