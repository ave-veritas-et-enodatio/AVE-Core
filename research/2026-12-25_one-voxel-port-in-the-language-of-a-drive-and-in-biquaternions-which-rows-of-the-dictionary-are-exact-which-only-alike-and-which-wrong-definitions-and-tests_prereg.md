# One voxel port in the language of a drive and in biquaternions: which rows of the dictionary are exact, which are only alike, and which are wrong? Definitions and tests

**Date:** 2026-12-25, 21:08Z by the clock · **Branch:** `analysis/voxel-pitch-kill-tests` (off `main` @ `73e324b5ab`) ·
**Lane class:** test note, hypothesis level, *mine*. Eighteen lines, Q2200 to Q2217. **None is worked by a script at this commit;** section 6 says which I have by hand. Paper only: tables of a few numbers, random cases, levels of one small net at fixed wave numbers. In Q2216 two complex numbers are carried through a ramp, with no net and no medium. No engine, no file on `main` edited, no claim minted.

**Tags.** *Kind:* one electron's wave and light, at one port, written in two languages. *Where:* Q2201 and Q2214 one voxel; Q2204, Q2210 and Q2213 the bulk, for waves much longer than a voxel; Q2207 a machine on a bench. *How fast:* at and near the electron's rest rate, $7.76\times10^{20}$ radians a second, far below a voxel's own. *How strong:* small signal, but for the hard push in Q2216. *Depends on our net:* only Q2201, Q2214 and Q2215 do; they take four alike ports.
**Inputs, named as Grant's ruling asks.** Planck's constant, light's speed, 377 ohms, the electron's charge and weight. Nothing here derives one of them.
**Put in by hand:** that a port passes a wave of two parts (spin one-half); the size of the tie between the two halves; that light's potential turns the phase of a charge.
**Working assumption, where it is used:** no voxel has a state of its own, only the whole does. The numbers at one port in Q2214 are the whole wave's numbers at that place.
**Labels.** *Grant*: Grant's own words. *Standard*: textbook or published. *Mine*: un-audited. *Identity*: could hardly fail.

## 1. What is asked, and by whom

*Grant*, project chat, typed 2026-12-25. 20:49Z: "I feel like we need to combine biquarternions and our motor view". 20:51Z: "what if the offset is equal from both forward and backward spinning? each causes an opposite contraction? or why do we say it comes from one side?"

**The steps are the coordinator's, not Grant's.** It sent a dictionary, marked as unchecked, and asked for each row: exact, only a likeness, or wrong; then for one equation for one voxel port in both languages; then for what stays outside. To the second question it had answered, unchecked: the tie is mutual like $M_{12}=M_{21}$; plus voxels up by half the offset and minus voxels down by half is a differential change and gives the weight; when the electron moves, one half's waves squeeze and the other's stretch by the same factor. It asked whether common and differential come out as separate parts of the biquaternion, and to keep plus and minus voxels apart from forward and backward halves. The framings step worked some of the rows by numbers at 20:54Z (its own script, unchecked by others); Q2200, Q2202 and Q2204 go over the same ground with other code.

## 2. The dictionary as it was sent

| Motor | Biquaternion | Electron or light |
|---|---|---|
| Clarke's common (zero) part | scalar part | charge |
| Park | rotation part | turn, phase and spin |
| forward and backward fields that change strength as one moves | boost part | speed and energy |
| saliency, $L_d-L_q$ | what links the two halves | weight |
| $V$ and $I$ together | $E+iB$ in one number | light |

With it: "forward half grows and backward half shrinks by the same factor, so their product stays fixed. That fixed product is its weight", and "a normal field-oriented drive with one extra knob, and that knob is relativity".

## 3. When does a row count as exact?

- **Exact:** the two sides are one equation or one table, term by term, every symbol on one side named on the other, for random cases to rounding, with no limit taken.
- **Only alike:** the shape is the same, but a term, a sign or a number of parts has no partner, or the two agree only in a limit.
- **Wrong:** there is a case where the two sides give different answers.

## 4. Words and symbols

- **Quaternion:** a scalar and three directions $i,j,k$. **Biquaternion:** the same with complex numbers. $I$ is the square root of $-1$ that commutes with all of them; an engineer's $j$ in $e^{j\omega t}$ is this $I$ and not the direction $j$.
- **The two halves:** $\psi_R$ and $\psi_L$, two complex numbers each. $\Phi$ is one biquaternion that holds both: as a two by two table its columns are $\psi_R$ and $i\sigma_2\psi_L^*$. $\Phi^\star$ is the same with $I$ turned into $-I$ and the directions left alone.
- **Forward and backward at a port:** what runs out along the port's axis $n$, and what runs in. **Tie:** what turns one into the other, at the rate $\omega_0=mc^2/\hbar$.
- **Park angle, saliency, slip, back EMF:** as in a drive. $L_\Sigma=\tfrac12(L_d+L_q)$, $L_\Delta=\tfrac12(L_d-L_q)$.
- **n:** the transformer ratio in amplitude, $n^4=(1+v/c)/(1-v/c)$. At $0.6c$ it is $\sqrt2$, so strengths change by 2 and 1/2.
- **Plus and minus voxels:** two kinds of voxel at different places, with ties of opposite sign. That is a *where*. Forward and backward is a *which way*.

## 5. The lines, fixed before any script

*The rows.*

- Q2200: "written as i, j, k, three phase currents have scalar part nought in every case. Clarke's zero part is their share along (1,1,1), the axis that Park turns about. So 'Clarke's zero part is the scalar part' is wrong for three phases. It is charge only by Kirchhoff: the sum of the currents is the rate at which the star point charges"
- Q2201: "on a voxel with four alike ports the same step is exact. The table that takes four port numbers to their sum and to the sum of each number times its port's direction is, up to one scale for each, a turn without loss; the sum is the scalar and the three others the vector of one quaternion, and nothing is left over. Of 3, 4, 6, 8 and 12 ports, four is the only number for which a scalar and a full vector use up all ports"
- Q2202: "Park is a turn about one axis, done from both sides with half the angle. After one full turn of the rotor the currents are back and the half-angle number is back with a minus. Two Parks always commute; turns about two ports' axes do not. So Park is exact as a turn, and it is one of the three turns in space"
- Q2203: "in the electron a turn in space acts from the left and the phase of the charge from the right, and each passes through the other unchanged. Of all changes that keep the strength, the tie lets through three on the left, the turns in space, and one on the right, the charge's phase. A drive has one shaft angle for both"
- Q2204: "a boost along a port's axis is an ideal transformer between what runs out and what runs in there: times n and over n in amplitude, for both spin directions, if forward and backward are taken by the way of travel. The product of the two field strengths stays fixed and is the weight. The two shares of one electron, (1+v/c)/2 and (1-v/c)/2, have a fixed sum and not a fixed product"
- Q2205: "a slipping rotor sees the two fields at 1 - b and 1 + b of the line's rate, a fixed sum; the boost gives the two square roots of (1-b)/(1+b) and its inverse, a fixed product; one common factor, 1/sqrt(1 - b^2), turns the one pair into the other. So a drive has this knob already to first order, and the common factor is what relativity adds. Back EMF is the first-order part of the same boost on E + IcB"
- Q2206: "in a motor the two fields turn opposite ways at one place. The electron's two halves at rest have the same spin and run opposite ways, and two halves of opposite spin have a tie of nought between them. So 'forward and backward spinning' has to read 'running': the motor unrolled into a line, and two of them at each port, one for each spin direction"
- Q2207: "the flux of a salient machine, L_sum i + L_delta e^{2j theta} i*, written for the forward current and the conjugate of the backward one, and the electron's rest equation for its two halves are one two by two table with the names changed, the angle included. A locked salient rotor on alike capacitors turns a forward field into a backward one at half the distance between its two resonances, with more than 99.9 per cent of the power at a saliency of 1 per cent; a round one never does"
- Q2208: "V and Z0 I on a line and E and cB are one pair, and Maxwell's four equations have the electron's own left side. But V + Z0 I and V - Z0 I sort light by its way of travel, and E + IcB and E - IcB by its hand: a wave running one way has only one of the first two and can have both of the second. And light has no tie"

*Common and differential, and Grant's question.*

- Q2209: "the tie is mutual: fed alike the two halves together keep their strength, fed unequally they gain or lose it. Lifting one of the two standing waves by the whole offset, or lifting one by half and lowering the other by half, gives the same weight to rounding; what differs is a level common to both, and an even voltage takes that away. A lone half has no weight"
- Q2210: "in motion the forward half is n^2 times stronger and the backward one n^2 times weaker; the forward half runs n^2 times longer before the tie turns it and the backward one n^2 times shorter; the mean of n^2 and 1/n^2 is 1/sqrt(1 - v^2/c^2). At rest there is neither. Both halves share one wavelength. So 'one half's waves squeeze and the other's stretch' is right for light that runs to and fro in a box, where the pattern the two make together is shorter by that mean, and wrong for the wavelengths of an electron's tied halves"
- Q2211: "in the biquaternion the two halves in step and out of step are its imaginary and its real part, the d and the q axis. A level alike on both is a voltage; a level opposite on them is the weight. That is one split. Another is scalar against vector: sum and differences over the four ports, or charge against current and energy against momentum in the electron's flow. The two splits are not the same one"
- Q2212: "on a line whose voxels have ties of +M+d and -M+d in turn: more M on both alike gives no weight and slows the electron; d gives weight; both are multiplied by 1/sqrt(mean of e^{2f} times mean of e^{-2f}), f being the running sum of the tie along the line over c, to 1 per cent for M up to one radian a voxel. So plus up by half and minus down by half, in strength, is one shared offset in signed level. Neither is gravity, which slows every rate alike"

*One equation.*

- Q2213: "(d/dt + I c grad) Phi = (q/hbar)(phi - I c A) Phi k - w0 Phi* k, with Phi* for the star above, is Dirac's equation with light's potentials, for 1,000 random sets of waves, slopes and potentials to 1e-12. On one port's axis it falls apart into two pairs of lines, one pair for each spin direction, each with a forward line, a backward line and the tie, and light's potential as the Park angle. With E + IcB in place of Phi and -(Ic/eps0)(rho - I J/c) on the right, the same left side is Maxwell's four equations, for 1,000 random sets to 1e-12"
- Q2214: "one voxel with four ports along n_j: out_j = e^{-I mu} A + e^{I mu} n_j B + e^{I delta} (in_j - A + n_j B), with A the mean of in_l and B the mean of n_l in_l, plain quaternions and three phases. This is the voxel of section 9HA. With a delay and light's Park angle on every contact its long waves obey Q2213 at a third of the contact's speed, to 1 per cent, with one electron and no twin at its level; and at a port that looks along the travel, power out over power in, in the electron's own spin line, is (1+v/c)/(1-v/c) to 1 per cent"
- Q2215: "the simplest rule of all, 'to hop through port j is half a turn about that port's axis', gives the same equation for long waves, with the real part of the biquaternion on one kind of voxel and the imaginary part on the other. But it has whole lines of further waves at the electron's level, so as it stands it is out"
- Q2216: "two complex numbers, carried through a ramp of the drive as a motor would be simulated, bring an electron from rest to 0.6 c with shares (1+v/c)/2 and (1-v/c)/2 to 1e-3 at a hundredth of 1.32e18 V/m; power in less energy stored is nought to 1e-9 of its rest energy; the tie holds mc^2/gamma and the motion gamma m v^2. A push near 1.32e18 V/m leaves it in the other standing wave with the chance exp(-pi E_c/E) to 1 per cent: the tie loses step, and that is the making of a pair"

*What stays outside.*

- Q2217: "what leaves all turns and boosts alone and keeps the strength is four numbers, all on the right of the one biquaternion. Color needs eight. So color does not fit into one and does fit three alike ones. The weak force takes one half only and needs the neutrino's biquaternion beside it. Gravity changes the rates in front, c and w0 from place to place, and not the signal"

## 6. What I have by hand, and where it could fail

- **By hand, and mostly identities:** Q2200 to Q2206, Q2208, Q2209, Q2211, Q2213, Q2217. A sign or a factor of two could still be wrong, and then the row or the equation is.
- **By hand, from known theory:** the first half of Q2207; the factor in Q2212; the lines of further waves in Q2215 (at one coordinate nought they lie where $3\cos Y\cos Z=1+\cos Y+\cos Z$); the chance in Q2216, which is Landau and Zener's and, for an electron, the leading term of Schwinger's.
- **Could fail:** the second half of Q2207; the 1 per cent in Q2212; the share at the port in Q2214; the size of the shares in Q2216.
- **Would count against joining the two views at all:** if Q2213 or Q2214 failed, or if the row of the weight could be had only by a term that a machine can not have.
- **What none of these shows:** that the vacuum has voxels. Every line that holds says that known physics can be written in a drive's words. A row that is exact is a translation and not a cause.

## 7. Energy ledger, as far as it can be written now

*In:* what comes in by a voxel's four ports. *Out:* the same power, for a voxel without loss. *Stored:* the electron's $\gamma mc^2$, of which $mc^2/\gamma$ in the tie and $\gamma mv^2$ in the motion. *Who pays:* for a real speed-up the light field that pushes, $q\,\mathbf E\cdot\mathbf v$; for a pair the same field; for a change of observer nobody, because nothing is changed but the one who looks. *Not paid by anything here:* light's noise.

## 8. Sources

Clarke and Park as turns: O'Rourke and others, IEEE Trans. Energy Conversion 34, 2070 (2019), <https://dspace.mit.edu/bitstream/handle/1721.1/123557/Final_Submission__Open_Access.pdf>. Mean and differential inductance, the second with twice the rotor's angle: <https://arxiv.org/abs/1902.02430>. The electron's equation in biquaternions, Lanczos 1929, and its history: Gsponer and Hurni, <https://arxiv.org/abs/hep-ph/0112317>. Machines and Schrödinger's equation as circuits: Gabriel Kron, 1945, <https://en.wikipedia.org/wiki/Gabriel_Kron>. The strong push as Landau and Zener's crossing: Fukushima and Shimazaki, <https://arxiv.org/abs/1907.12224>, after Cohen and McGady, <https://arxiv.org/abs/0807.1117>. Complex quaternions for spin and boosts, octonions for color: Furey, <https://arxiv.org/abs/1603.04078>. On this branch: section 9HA (the voxel with two halves), 9JA (the four ports as sum and differences), and the step on a sponge of plus and minus voxels.

**Nothing here is a ruling.**
