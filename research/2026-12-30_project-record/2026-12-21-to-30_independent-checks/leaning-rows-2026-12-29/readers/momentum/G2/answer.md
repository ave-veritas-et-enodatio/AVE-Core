**Short: yes, they exist, so a flat "can't" is false.** Units s = c = 1.

## G2.1 Candidates
| | kept at every part? | meet? | directions | price |
|-|-|-|-|-|
| (a) spin chain (XXZ, XYZ) | yes: the energy flow itself | yes, but only pass with a delay | one | endless extra kept amounts; a sideways field breaks it |
| (b) mover gas | yes, whole numbers | yes | movers few, sound all | sound fades; no sideways waves; a state of rest |
| (b') hopping quantum movers, label p = m c_i, meetings keep the sum of labels | yes; finite states, energy floor | yes | a handful | label not tied to the count k; beams don't spread |
| (c) free light, centered differences | yes: D x B | no | all | no meeting |
| (d) endless states (continuous space cut into boxes) | yes | yes | all | no smallest width really |
| (e) random still grid, waves only | no | yes | all | scatters, range ~1/(s^3 k^4) |
| (e) dice each tick, labels kept | yes | yes | sound: all | fades like (b) |
| (f) links everywhere (field with a top count) | only in all | yes | all | density has long tails |

All hold their places.

(a) Checked: remainder 1e-16. J_E/(v^2 P) for the longest wave is 0.791, 0.903, 0.945 at 8, 12, 16 parts, heading to 1. In two or more directions, spin-1/2 XY and XYZ rows are proved to have no nontrivial local kept amount ([Shiraishi, Tasaki](https://arxiv.org/abs/2412.18504)).

(b) Sound pace is mover pace/sqrt(D): movers at c give sound slower than c. Height falls to 1/e over N/(s k^2). My tables give N = 3.3 to 5.2 (six-way grid, no memory between movers); the best printed table about 14 (from memory). For energy, halve it. With N = 2 to 14:
- k = 1e14, 1e25 m: s below 2e-53 to 1.4e-52 m. At s = 1e-31 it fades within 2 to 14 km.
- k = 1e-6: s below 2e-13 to 1.4e-12 m.

With real numbers and the mirror rule f' = 2 f_even - f, small waves don't fade; the sum stays exact.

## G2.2 Best build
Each part holds ten numbers: h > 0 (energy), P (momentum), B, D. Brenier's enlarged Born-Infeld light, put on rows by me (not found in print). Let t=1/h, v=P/h, b=B/h, d=D/h; {.} = mean of a link's two ends; M_a = {v_a}/{t}; dc_a f = [f(x+e_a)-f(x-e_a)]/2, also used in curl.

Flow through link x to x+e_a:
- of h: M_a
- of P_c: M_a{v_c} - {B_a b_c + D_a d_c} - delta_ac {t}

dh/dt, dP/dt = flow in minus flow out. Summed over a:
- dB_c/dt = -(out minus in of M_a{b_c}) + B_a dc_a v_c - (curl d)_c
- dD_c/dt = -(out minus in of M_a{d_c}) + D_a dc_a v_c + (curl b)_c

**Exact:** energy and momentum at every part. Energy flow = P (a link mean).

**No runaway (proved, finite grid):** S = sum (1+P^2+B^2+D^2)/(2h) is kept too. With sum h fixed, h can't reach zero and all stays bounded.

**Checks:**
- `rows.py`: 300 random states, remainders at most 4e-16.
- `ticks.py`: whole-number tick version (simple centered flows), 20 dice starts, 40 ticks: remainder 0, runs back exactly. Runaway not excluded there.

## G2.3 Is it like light?
Largely, as a classical field. Small waves: w^2 = sum sin^2(k_a): two sideways patterns, no fading, all directions, same pace up to (ks)^2/6. They meet (checked: grows as height cubed).

Missing:
1. P = D x B holds only up to (ks)^2 (checked). In a plane wave h and P travel by themselves, so energy can run ahead of its light by L(ks)^2/2: 5e-10 m for k = 1e14, s = 1e-31, L = 1e25 m. Longer links shrink this.
2. A third, lengthwise pattern at pace c; P can also sit still. Warning: this is a store of momentum in the part, close to recoil under another name.
3. Eight copies of light (k_a near pi).
4. B and D are not exactly kept once waves meet (they are in the tick version).
5. A quantum version with an energy floor.

All "not found", not proved impossible. Known proved bans are narrow: the spin result, and standard nearest-neighbor Klein-Gordon chains, which cannot keep both energy and momentum ([Dmitriev and others](https://arxiv.org/abs/nlin/0506002), only title read).

## G2.4 Words to add
"Rows that hold their places **do not in general** keep **the waves' own** momentum exactly **at each part, once waves meet, if the parts store nothing but the wave**. The grid alone guarantees only the total count, up to whole turns 2 pi/s."

Exceptions: free waves; solvable chains; movers with a momentum label; parts storing momentum as a number; endless states. Even so, this is no proved ban.

Also: in the simple model an isolated meeting of quanta with total energy under 2 hbar c/s (6e5 J at s = 1e-31) can't make a whole turn, so before equals after exactly, though not part by part.

**Sure:** the books, S, small waves, gas scaling. **Likely:** novelty, 14. **Would change it:** a general ban for parts without a store. Page-reading ran out: Brenier's equations are from memory, checked by my numbers.
