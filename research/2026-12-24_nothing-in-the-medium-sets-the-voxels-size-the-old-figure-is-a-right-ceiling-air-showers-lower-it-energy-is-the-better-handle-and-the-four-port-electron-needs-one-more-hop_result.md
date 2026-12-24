# Nothing in the medium sets the voxel's size: the old figure is a right ceiling and was never a size, a published limit from air showers lowers it about twenty-five times, energy is the better handle, and on the four-port net the electron's wave needs one more hop

**Date:** 2026-12-24, 04:55Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** result note, hypothesis level. Paper only: waves and levels on fixed nets, sums, arithmetic on published limits. No engine, nothing stepped in
time, no file on `main` edited, no claim minted.

Prereg-file: `research/2026-12-24_what-sets-the-voxels-size-the-old-limit-worked-again-on-three-nets-with-the-electrons-wave-and-with-uneven-voxels-and-as-an-energy-definitions-and-tests_prereg.md`
Prereg-commit: `711a2122f28b0dd73538012411d7fd394b098809`

**Tags.** *Kind:* limits from measurement on one length, and a count of dials against conditions. *Where:* the bulk medium. *How fast:* from long waves to the top of the
band. *How strong:* small signal. *Depends on our net:* the answer does not; the numbers do, and are given for three nets.
**Inputs, named as his ruling asks.** Planck's constant (an input by his ruling of 2026-12-23), light's speed, the fine-structure constant, the electron's weight, Newton's constant (section 6
only), the published limits of section 9. **Dials of the medium:** the spacing d, the inertia of a contact, the stiffness of a ring, the charge's hop, its link, the pull on a contact.
**Labels.** *Grant*: his words. *Standard*: textbook, from memory. *Mine*: un-audited. *Added after*: not in the fixed lines. *Bookkeeping*: could not have failed.

---

## 1. The answer

*Grant*, spoken, 04:13Z: "What's setting our voxel size, and did we solve for that correctly?" and "Is size the right way to think about it, or is amount of energy a better way?"

- **Nothing sets it, and it was never solved for.** What the branch carries is a ceiling: how large a voxel could be before light would have been seen to misbehave. The medium has six dials and the measurements
  now in use fix five. The one left over is the size. Make every voxel a million times smaller, move three other dials to match, and every number the branch now checks comes out the same.
- **The ceiling was worked correctly.** Built again from the spheres' places by new scripts: $5.0\times10^{-28}$ m on our net, $5.3\times10^{-28}$ with the exact figure printed in the paper.
- **It is not the tightest.** The same slowing would keep light near a PeV from making showers in our air, and such showers are seen. That lowers the ceiling to about $2\times10^{-29}$ m on our net and
  $3.5\times10^{-29}$ on the four-port net (*added after*; the published limit takes an ordinary electron).
- **Why the count is huge.** Light has now been seen with 6.5 billion times the electron's rest energy, and the vacuum passes it. A net that can carry it needs at least 2 to 5 billion voxels along the electron's
  length, with nothing assumed about speeds. That it also arrives in step takes the count to at least $7\times10^{14}$, and the showers to at least $1.8\times10^{16}$. Each is a "no fewer than".
- **Energy is the better handle, and it is the same unknown.** A telescope measures light's energy, not a length. Read as the energy at the top of light's band, one measurement gives the same answer on three nets to 15 per
  cent; read as a size it differs by 3.2 times. The vacuum's cut-off is at least $4\times10^{11}$ GeV, a frequency near $10^{35}$ Hz, against the electron's $1.2\times10^{20}$ Hz. More energy means a smaller voxel.
- **New, and it bears on the present work: the four-port net treats electron and positron differently.** There the electron's wave runs ahead of light as its energy grows and the positron's falls behind, at first order in
  d. With light of 3.3 PeV arriving whole, d would have to be under $2.5\times10^{-41}$ m, a millionth of the Planck length. One more hop, three contacts long and a twelfth as strong, takes the effect away, and must
  then be set by hand. (Which of the two runs ahead depends on whether the sea is a quarter or three quarters full.)

**Headline, by the rule fixed beforehand: THE OLD FIGURE IS RIGHT AS A CEILING FOR LIGHT ON OUR NET. NOTHING IN THE MEDIUM SETS THE SIZE. AND WITH THE ELECTRON ON THE SAME NET THE CEILING IS FAR LOWER, ON THE FOUR-PORT NET BELOW THE PLANCK LENGTH
UNLESS ONE MORE HOP IS SET BY HAND.**

## 2. Every ceiling, and what it assumes

Largest d in meters. "Our net" is srs, three contacts a voxel; "four-port" is diamond.

| What is asked of the vacuum | What it assumes | our net | four-port | simple cubic |
|---|---|---|---|---|
| light of 3.3 PeV gets through at all | nothing about speeds | $7.3\times10^{-23}$ | $1.0\times10^{-22}$ | $2.1\times10^{-22}$ |
| light of all energies from one burst arrives in step | the net's roll-off is not cancelled | $5.3\times10^{-28}$ | $8.6\times10^{-28}$ | $1.7\times10^{-27}$ |
| light near 1 PeV makes ordinary showers in our air (*added after*) | the same, and an ordinary electron in the air | $2.1\times10^{-29}$ | $3.5\times10^{-29}$ | $7.0\times10^{-29}$ |
| light of 3.3 PeV does not part into electron and positron | the electron is the branch's hopping wave on the same net | no such wave | $2.5\times10^{-41}$; 7 to $8\times10^{-32}$ with the extra hop | 0.7 to $1.3\times10^{-31}$ |
| light of 3.3 PeV is not scattered out of its path | contacts uneven at random by 1 per cent | $1.2\times10^{-35}$ | $1.6\times10^{-35}$ | not worked |

Alone, the others say little: direction tests in laboratory cavities allow $3\times10^{-15}$ m, the electron's sharpness $2\times10^{-20}$ m (and only if the charge sits on one voxel), and an electron of the highest energy known, shortened by its motion
and one voxel thick, $2\times10^{-22}$ m.

**No row gives a least size.** Nothing measured says that d is above anything.

## 3. The lines

- Frozen (V1): "the old limit: on srs built from its coordinates, with one inertia on every contact and one stiffness on every ten-ring, light's two waves go as omega = c k [1 - beta (k d)^2] with beta = 3/16 - S/24 to 1e-4 in 25 directions; and with the limit the branch used, 7.3e11 GeV, read as speed = c [1 - (3/2)(E/E_2)^2], the largest voxel that passes whichever way the burst lies is 5.0e-28 m to 2 per cent" **Holds.** Off by $4\times10^{-11}$ at most. $5.005\times10^{-28}$ m; $5.295\times10^{-28}$ m with the figure printed in the paper.
- Frozen (V2): "the other nets: on diamond and on simple cubic there are exactly two waves at each of 25 directions and three sizes of k, alike to 1e-9, with one long-wave speed to 1e-6; beta is (3 - S)/36 on diamond and S/24 on simple cubic to 1e-4; and the largest voxel is 1.62 times that of srs on diamond and 3.24 times on simple cubic, to 1 per cent" **Holds.** Two waves at all 75 wave vectors, alike to $3\times10^{-14}$; $\beta$ to $2\times10^{-11}$; ratios 1.6202 and 3.2404.
- Frozen (V3): "what the old limit leaves out: with a push of 0.01 of a ring's stiffness between the rings of one distance class, weighted by the cosine between their axes, light's two waves on srs part in speed as (k d)^p with p between 0.95 and 1.05 for at least one of the five nearest classes; on diamond and on simple cubic none of the five nearest classes parts them with p below 1.9 and at least one parts them with p between 1.95 and 2.05" **Fails in one clause.** On srs two of the five classes part the waves, with p 0.9999 and 0.9995, and three do not part them at all. On diamond three classes part them, with p 1.9999, 1.9997 and 1.9991. On simple cubic none of the five parts them at all, where the line said one would.
- Frozen (V4): "taking the roll-off away: (a) on simple cubic, a stiffness of 5/3 on each square and -1/12 on each flat pair of squares side by side, with an inertia of 4/3 on each contact and -1/12 on each pair of contacts in line, bring beta below 1e-5 in size in all 25 directions for both waves; (b) on srs and on diamond the one store that lets all rings through a contact push alike moves beta by the same amount in every direction to 1e-4, so that at any setting the spread of beta from least to greatest stays 1/36 and 1/54 to 1 per cent; (c) with (a), the next order and the delay the same burst allows at the highest energy used limit the voxel to between 1e-24 and 1e-22 m" **Holds.** (a) Largest $\beta$ left $3.2\times10^{-10}$. (b) Moved alike to $3\times10^{-10}$; spread 0.02778 and 0.01852 at every setting tried. (c) $1.18\times10^{-23}$ m, with the least next-order term, 0.00099, of 825 directions.
- Frozen (V5): "light must get through: the top of light's band is sqrt(3/2), sqrt(3) and 2 sqrt(3) times c/d on srs, diamond and simple cubic to 1e-3, and the highest-energy light seen then limits the voxel to between 1e-23 and 1e-21 m on each of the three with nothing assumed about speeds" **Holds.** 1.224745, 1.732051 and 3.464102. Ceilings $7.3\times10^{-23}$, $1.03\times10^{-22}$ and $2.06\times10^{-22}$ m.
- Frozen (V6): "the electron's wave on the same net: (a) on simple cubic with half a turn through every square, the energy near the meeting is hbar c q [1 - (S/6)(q d)^2], with no first-order term and alike for electron and positron, to 1 per cent; (b) on diamond with half a turn through every six-ring and the sea a quarter full, the energy is hbar c q (1 + a q d) for the electron and hbar c q (1 - a q d) for the positron, a = 0.2887 to 1 per cent in 25 directions and at every one of the eight meetings; (c) light parts into the pair above k^4 = 64 m^2/(S d^2) on simple cubic along an edge and along a diagonal, and above k^3 = 18 m^2/d on diamond, in units with hbar = c = 1, as found by seeking the least total energy on the exact levels, to 2 per cent; (d) with the highest-energy light seen the voxel is then below a figure between 1e-32 and 1e-30 m on simple cubic and between 1e-42 and 1e-39 m on diamond" **Holds.** (a) No first-order term above $5\times10^{-7}$; second order 1.0001 to 1.0002 of $S/6$, for both alike. (b) $+0.28867$ to $+0.28868$ for the electron, $-0.28867$ to $-0.28868$ for the positron. (c) $k^4$ at 0.9999 and 1.0000 of the formula, $k^3$ at 0.9995 and 0.9989; with the branch's own ripple as the rest rate, 0.998. (d) $0.73$ to $1.26\times10^{-31}$ m; $2.5\times10^{-41}$ m.
- Frozen (V7): "uneven voxels: with the inertia of each contact off by a random share sigma, a long wave is scattered out of its line at sigma^2 k^4/(2 pi n) in each unit of length, n being the contacts in a unit of volume, to 3 per cent by a sum over the exact waves at k d = 0.05 on srs and on diamond; with sigma of order one the voxel is then below 1e-34 m by the burst's light and below 1e-35 m by the highest-energy light from our own galaxy, and at 5e-28 m the contacts must be alike to better than 1e-12" **Holds.** The sum is 1.0016 to 1.0017 of the formula on srs and 1.0006 to 1.0007 on diamond. For $\sigma$ of one: $4.4\times10^{-35}$ and $5.5\times10^{-37}$ m on srs, $5.9\times10^{-35}$ and $7.4\times10^{-37}$ m on diamond. At $5\times10^{-28}$ m: alike to $3.7\times10^{-14}$ and $5.7\times10^{-14}$.
- Frozen (V8): "the other limits, each alone: direction dependence in laboratory cavities allows a voxel above 1e-16 m; the electron's sharpness allows one above 1e-21 m, and counts only if the charge sits on one voxel; an electron of the highest energy known, if it is a pattern in the medium, shortened by its motion and at least one voxel thick, allows one above 1e-23 m; so each is weaker than light's arrival times by 1e4 or more" **Holds.** $3.2\times10^{-15}$, $1.9\times10^{-20}$ and $1.9\times10^{-22}$ m. The last is weaker by $3.6\times10^{5}$.
- Frozen (V9): "what sets it: taken as logarithms, the five measured conditions now in use (light's speed, the electron's limiting speed, the fine-structure constant, the electron's rest energy and, on the fixed-pull reading, the strength of gravity) have rank 5 on the medium's six dials (spacing, inertia, stiffness, hop, link, pull); the one direction left free is d to s d, inertia to s times itself, stiffness and hop to 1/s times themselves, link and pull unchanged; so no condition now on the branch sets d" **Holds** (bookkeeping). Rank 5, free direction as written. If a ring's stiffness is the pull times d, the fixed-pull reading in full, there are five dials, rank 5, and nothing is left free.
- Frozen (V10): "as an energy: at the old limit hbar c/d is 3.9e11 GeV, 63 J and 7.7e14 electron rest energies, to 2 per cent; the same measurement read as a size differs between the three nets by a factor of 3.24, and read as the energy at the top of light's band it is 0.661, 0.577 and 0.577 of E_2, within 15 per cent of each other" **Holds.** $3.95\times10^{11}$ GeV, 63.2 J, $7.72\times10^{14}$; 3.240; 0.661, 0.577 and 0.577.

Reported, and the headline rule:

- Frozen (R1): "a table of every ceiling with what each one assumes; the electron's length in voxels at each; the limits on the electron's first-order term from fast electrons and from the Crab nebula, and the further hop that would take the term away on diamond; the roll-off of the electron's wave and of light on the face-centred net; the size of a ring-to-ring push that polarized bursts allow; and what could calibrate d, with what each route would need" Reported in sections 2, 4, 6 and 9.
- Frozen (S1): "headline, by clauses. If V1 holds, THE OLD FIGURE IS RIGHT AS A CEILING FOR LIGHT ON OUR NET, else THE OLD FIGURE IS WRONG. If V9 holds, NOTHING IN THE MEDIUM SETS THE SIZE, else THE MEDIUM SETS THE SIZE. If V6 holds, AND WITH THE ELECTRON ON THE SAME NET THE CEILING IS FAR LOWER, ON THE FOUR-PORT NET BELOW THE PLANCK LENGTH UNLESS ONE MORE HOP IS SET BY HAND. A clause whose line fails is written as failed" As in section 1: all three clauses are met.

Nine lines hold. V3 fails in one clause.

## 4. What was found

**The electron on the same net (V6).** The branch's electron is a unit lifted out of a filled sea. On simple cubic the sea ends at the middle of the levels, and what lies above is the mirror image of what lies below, so electron and
positron are alike. On the four-port net it ends two hops off the middle, and above and below are not alike. In electrical terms the carrier sits off the center of the pass band, so the upper sideband runs fast and the lower one slow. The skew is $0.2887\,qd$ of
the energy, plus for one and minus for the other, in every direction and at all eight meetings. The levels are $\pm\sqrt{4\pm V}$ to $5\times10^{-15}$, whether the background is written as signs on the contacts or as the 120 degree twist.

- *It cannot hide in the size.* Even at the size gravity would suggest (section 6), $3\times10^{-35}$ m, it is a million times too strong. At $5\times10^{-28}$ m the electrons of LEP would already have outrun light and
  lost their energy; that alone asks for d under $3.9\times10^{-29}$ m (*added after*; beam energy carried from the branch).
- *It can be taken away.* A hop of three contacts at 1/12 of the direct hop cancels it in every direction. At $5\times10^{-28}$ m it must be right to one part in $10^{13}$, at $3\times10^{-35}$ m to about one part in a million. A hop of two contacts cannot do it. Nothing found
  makes 1/12 natural.
- *Two other nets do not have it.* On simple cubic and on the face-centered net, where the branch also has the electron's wave, electron and positron are alike and there is no first-order term (face-centered: *added after*).

**Showers, whatever the electron is** (*added after*; an estimate, leading form only). If the electron's wave rolls off more strongly than light's, light parts into a pair. If less, light can hardly make pairs in air. At the ceiling from arrival times the rate near 1 PeV would be five
millionths of the usual one. The two effects meet only where both roll off alike to about a per cent. Even there, scaled to the 3.3 PeV light now on record, d is under about $2\times10^{-29}$ m on our net and $3\times10^{-29}$ on the four-port net. So this ceiling does not
lean on what the electron is.

**Uneven voxels (V7).** Each contact that differs from its neighbors scatters a little light, as a bump of impedance on a line sends back a little of the signal. The loss grows as the fourth power of the frequency. So at $5\times10^{-28}$ m the contacts must be alike to 4 to 6 parts in
$10^{14}$. Voxels uneven by 1 per cent have to be near the Planck length. Smaller voxels may be sloppier: at $3\times10^{-35}$ m, 0.2 per cent is enough. Uneven rings give the same loss. This hardly depends on the net.

**What light's clean travel leans on (V3).** On our net two of the five nearest kinds of ring pairs, if they pushed on each other at all, would turn the plane of light as it travels. Polarized bursts allow such a push at no more than 2 parts in $10^{24}$ of a ring's
stiffness at the ceiling. On the four-port net the same push only parts the two waves at second order, and about 2 parts in $10^{9}$ is allowed there (a rough figure, *mine*). The four-port net is much the safer here. *The clause that failed:* on simple cubic none of
the five parts them, because a square's neighbors in its own plane and those stacked over it lie at one distance and were given one push; a push between flat neighbors alone does part them, as the square of kd (*added after*).

**Could light be free of the roll-off (V4)?** Yes, by exact settings. On simple cubic four extra stores in exact ratios take it away in every direction and leave a ceiling of $1.2\times10^{-23}$ m from arrival times. On our net and on the four-port net one store is not enough: the
part that changes with direction stays. To allow a voxel ten times larger the settings must be right to a hundredth. Nothing in the medium asks for those ratios.

## 5. What sets it: the count

| Measured | Fixes this mix of dials |
|---|---|
| light's speed | $d\,\sqrt{\text{stiffness}/\text{inertia}}$ |
| the electron's limiting speed | d times the hop |
| the fine-structure constant, with Planck's constant put in | $\sqrt{\text{stiffness}\times\text{inertia}}$ |
| the electron's rest energy | the link |
| the strength of gravity, on the fixed-pull reading | the pull |

Five conditions, six dials. The free direction: d and the inertia up by any factor, stiffness and hop down by the same, link and pull as they were. It is the same for every net. *Standard:* this is why a lattice calculation can be made as fine as one likes.

## 6. What could set it

None is a claim. Each says what it would need.

| Route | What it gives | What it needs |
|---|---|---|
| **Gravity's strength** | about $3.3\times10^{-35}\sqrt{b/n_5}$ m, 2.07 Planck lengths times $\sqrt{b/n_5}$ (carried from the branch, worked again) | his ruling that the pull on a contact is fixed, asked on 2026-12-23; and the two pure numbers $b$ and $n_5$, which tie the pull to gravity's variable and to a ring's stiffness. With them the stiffness stops being a dial of its own, five dials meet five conditions, and d is fixed |
| Light seen to slow | d at once, from the slowing and the net's shape number | a measured slowing. One published hint, below |
| A particle one voxel wide | d as a number times its Compton length | such a particle |
| The fine-structure constant at the grain | d from a slow logarithm: ten times in size moves 137 by 0.49 for each charged copy (*standard*) | a medium whose shape fixes the impedance of a contact. Ours does not |

**The hint.** One air shower of about 300 TeV, seen 4,536 seconds after the burst GRB 221009A, should not have survived the trip. Ofengeim and Piran (2025) read it as light slowing with the square of its energy, at $1.6\times10^{12}$ GeV. On our net that would be a voxel of 1.5 to
$3.2\times10^{-28}$ m, on the four-port net 2.3 to $5.1\times10^{-28}$. I would not use it: it is a single event, the chance that it does not belong to the burst is put near one per cent, and the scale is ten times below the shower limit.

## 7. As an energy

$\hbar c/d$ and d are one unknown, joined by light's speed and Planck's constant, which is an input. At $5\times10^{-28}$ m it is $3.9\times10^{11}$ GeV, 63 joules, $7.7\times10^{14}$ electrons. That is the energy of one quantum of light whose wave is about as short as the net can carry. **It is not energy
stored in a voxel.** For an electrical engineer the plain word is bandwidth: we have not measured the voxel, we have measured that the vacuum passes light without delay distortion up to a certain frequency, so its cut-off must lie far above. The cut-off hardly depends on
the net; the size does.

## 8. For Grant, and for the single document

1. **May the pull on each contact be taken as fixed hardware?** Already asked. It is the one question on the branch whose answer would let the size be calibrated, once two pure numbers are worked out.
2. **The four-port net:** put in the further hop by hand, or carry the electron on a net where it and the positron are alike? What is already worked on the four-port net stands as worked. What is in question is whether that net, with one
   plain hop, can hold the electron.
3. Lines that quote a cost "at the coarsest grain" stay right as least values. At $2$ to $3.5\times10^{-29}$ m they rise fifteen to twenty-five times.

**What this cannot show.** The size. That a voxel exists. That the electron is a hopping wave: V6 holds for the branch's present picture. That light and the electron share one long-wave speed: here that is set by hand, and a smaller voxel does not mend it (*standard*, from memory:
Collins and others 2004). That d was the same when the light left. **Not done:** the two pure numbers of the gravity route; loops of the charge on light; any run.

**Checks.** The nets were built again from coordinates, without the branch's own net code, and gave the branch's older figures. V6 was worked in three forms that agree to $5\times10^{-15}$, and its last step once more with the branch's own ripple as the rest rate. V7 was worked by the textbook
dipole and by a sum over exact waves. Nobody independent has checked any of it. Scripts and saved outputs: `research/2026-12-23_spherical-voxel-working-scripts/voxel-size/` (about 20 seconds; needs numpy and scipy).

## 9. Published limits used

Read today through a page reader that works from stored copies of the arXiv pages, not from the typeset papers.

- *Arrival times.* LHAASO Collaboration, Phys. Rev. Lett. 133, 071501 (2024), <https://arxiv.org/abs/2402.06009>: $6.9\times10^{11}$ GeV for light slowing with the square of its energy, 95 per cent, from light of 0.2 to 7 TeV; speed read as
  $c\,[1-\tfrac32(E/E_2)^2]$, which is the convention the branch had taken from memory. Three later readings of the same burst give more: $1.2\times10^{12}$ (<https://arxiv.org/abs/2312.09079>), $1.5\times10^{12}$ (<https://arxiv.org/abs/2511.05062>) and $1.0\times10^{13}$ GeV
  (<https://arxiv.org/abs/2508.00656>). By the rule the weakest is used. It moves the old ceiling by 6 per cent, so the old one stands and both are shown.
- *Highest-energy light.* LHAASO Collaboration, National Science Review (2026), <https://arxiv.org/abs/2512.16638>: $3.735\pm0.411$ PeV from Cygnus X-3, $8.95\pm0.96$ kpc away. Used: 3.32 PeV and 8.0 kpc.
- *Showers.* Satunin (2021), <https://arxiv.org/abs/2106.06393>: $1.7\times10^{13}$ GeV, 95 per cent, from a shower of 957 TeV.
- *Electrons of the Crab nebula.* Second-order term, either sign: $2\times10^{16}$ GeV, Liberati and others (2012), <https://arxiv.org/abs/1207.0670>; on simple cubic 1.7 to $3.0\times10^{-32}$ m. First-order term: $10^{-5}$ in Planck units, Maccione and others (2007),
  <https://arxiv.org/abs/0707.2673>; on the four-port net $2.8\times10^{-40}$ m. Its highest light: $1.12\pm0.09$ PeV, <https://arxiv.org/abs/2111.06545>.
- *Direction.* $10^{-17}$ at a wavelength of 1064 nm, <https://arxiv.org/abs/1002.1284>. A microwave test is tighter, <https://arxiv.org/abs/1412.6954>, but at a far lower frequency, where the net's effect is far smaller.
- *Polarized burst.* $10^{-16}$ in Planck units, <https://arxiv.org/abs/1408.4121>. *Sharpness.* 10.3 TeV, Bourilkov (2001), as listed by the Particle Data Group, <https://pdglive.lbl.gov/view/S054CTE>.
- *The 300 TeV event.* Ofengeim and Piran, Phys. Rev. D 112, 083055 (2025), <https://arxiv.org/abs/2508.07153>; Galanti and Roncadelli, Phys. Rev. Lett. 137, 111002 (2026), <https://arxiv.org/abs/2504.01830>.

## 10. Sources on the branch

- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:222: "below about $5\times10^{-28}$ m if light is on the net"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:224: "at least $7.7\times10^{14}$ | Not explained by anything on the branch"
- `research/2026-12-23_spherical-voxel-effort_WHERE-IT-STANDS.md`:550: "Is a fixed pull on each contact acceptable as hardware"
- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`:208: "With the usual convention $E^2 = p^2c^2\,[1 - (E/E_{QG,2})^2]$ (*from memory, not"
- `research/2026-12-21_contact-pattern-medium-wave-and-charge-count_result.md`:217: "one number per contact | spread of arrival times | about $5\times10^{-28}$ m"
- `research/2026-12-21_voxel-pitch-node-locked-matter-kill-tests_note.md`:141: "LEP 2000, 104.5 GeV | 204,500"
- `research/2026-12-23_both-hands-at-one-level-found-on-simple-cubic-diamond-and-face-centred-with-half-a-turn-through-their-rings-not-on-our-net-whose-hand-sets-the-two-hands-apart_result.md`:108: "level of the meeting | 0.0000 | $\mp$2.0000 | 0.0000"
- `research/2026-12-23_linking-the-two-hands-a-ripple-gives-a-rest-rate-on-simple-cubic-and-diamond-and-holds-the-two-copies-equal-on-our-two-nets-only-an-uneven-link-does_result.md`:173: "along a body diagonal of the cube, wave vector $(\pi/a)(\pm1,\pm1,\pm1)$"
- `research/2026-12-24_one-port-locked-to-one-neighbor-first-pass-at-the-wrong-level-on-the-four-port-net-the-electrons-place-is-two-hops-below-the-middle_result.md`:21: "Its cones, which are what stands for the electron, are two hops below the middle"
- `research/2026-12-23_a-law-for-the-contacts-delay-only-a-fixed-force-on-each-contact-with-a-fixed-action-gives-the-measured-slowing_result.md`:136: "Is a fixed pull on each contact acceptable as hardware, in place of a speed?"
- `research/2026-12-23_why-the-spacing-closes-near-a-mass-a-net-of-fixed-pulls-does-not-hold-its-shape-and-one-over-distance-is-gausss-law_result.md`:180: "the grain is $2.07\sqrt{b/n_5}$ Planck lengths. Neither pure"
