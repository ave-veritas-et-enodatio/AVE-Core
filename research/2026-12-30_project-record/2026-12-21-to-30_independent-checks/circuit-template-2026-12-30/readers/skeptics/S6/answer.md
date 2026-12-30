# S6. Point 24, a mirror at a black hole

Units G = c = M = 1. `mirror_ringing.py` reruns byte for byte, D's `books_medium.py`, `robin.py`, `robin7.py` too. I didn't rerun D's scans; my own solver (`tones.py`) gives the same tones. arXiv 2610.12429 I read only through a fetch tool's summary; my sum gives its Planck-length echo, 292 ms (0.230 s for 63 suns, no spin).

| Mirror at | odd, psi = 0 | odd, slope = 0 | even, psi = 0 | even, slope = 0 |
|---|---|---|---|---|
| 7 | 0.380, Q 0.43 | 0.589, Q 1.57 | 0.359, Q 0.42 | 0.565, Q 1.55 |
| 3.5 | 0.819, Q 0.68 | 0.959, Q 2.27 | 0.767, Q 0.64 | 0.928, Q 2.13 |
| 3.3 | 0.872, Q 0.73 | 0.987, Q 2.43 | 0.818, Q 0.68 | 0.959, Q 2.26 |

(pitch over the open hole)

**24a. HOLDS IF "No spin anywhere" goes: that is wrong.** The books' wave equation (no spin) gives 0.2648 - 0.1439 i by my method too. The rule 18/49 has a spin form (`orbital_resonance.py:425-436`). At spin 0.67 the Kerr correction file finds one spin factor 9.2 % below Einstein's pitch, the other 2.5 % above. The code carries the second. GW250114 reads 2 % above, give or take 2 (D's figure).
*Sentence:* "The sum puts a mirror into Einstein's empty space. The books have a medium, and two ringings that disagree: a rule (18/49, 0.98 of the pitch, Q 2, not a solved wave) and their own wave equation (0.71, Q 0.92, no spin). With spin the rule has two versions: 9.2 % low at spin 0.67, which the measurement strikes, or 2.5 % high, which it allows."

**24b. HOLDS, with other numbers.** The paper's 0.1 is distance on the spot, 0.001 in radius, so the untested stretch runs from 2.001 to 7. For both kinds (D tried free phases on one), pitch within 4 % and damping time within 10 % works from 3.1 to 3.4. At 3.2 one mirror (slope 0.04 psi) copies the slowest tones of l = 2, 3 and 4 to 2.3 % in pitch and 7 % in damping time. The first overtone of l = 3 and 4 dies 30 % sooner and would tell.
*Sentence:* "Tested: up to 0.1 GM/c2 of proper distance (echoes, one event, first echo) and at 7 (pitch). Between, at 3.1 to 3.4, a mirror of the right phase copies the slowest tones; overtones could tell. No sum with spin was done."

**24c. HOLDS, a little mild.** Over every lossless phase, both kinds, the slowest tone at 7 never passes 0.64.
*Sentence:* "0.36 to 0.59 for the two plain conditions and both kinds, never above 0.64 for any phase. Print 'psi = 0' and 'slope = 0', not a sign."

**24d. HOLDS IF; "every kind of hardware with parts" and "only a smooth space can hide there" FALL.**
What stands: one voxel out is 1e-36 GM/c2, inside the tested 1e-41 to 1e-1. The echo is due after 0.209 s (63 suns, no spin) and 0.265 s for the event's own hole (GW250114; searched 12 to 300 ms). The paper needs constant reflectivity, Kerr outside, first echo, small waves. Limit: 0.06 in amplitude.

1. *Grain counted from far away:* a radius step of 1e-31 m is 2.7e-13 m on the spot, echo 0.103 s, still struck. Only a grain counted in light's travel time escapes: endless voxels fit.
2. *Parts that fall in:* no mirror, not struck.
3. *The edge moves out:* the strongest. 8e-25 J falling in carries the edge past a still mirror one voxel out. In print (arXiv 1902.08180, by summary): after a merger of equals a still surface survives only beyond r = 2.025, 0.45 of proper distance. That swallows the whole searched range.
4. *Only some pitches:* at rest one voxel out the wave is 4.2 voxels long (no spin) or 9.4 (the event), so a flat -1 is a pick. My estimate: a mirror with -1 over less than about 6 % of the band's weight escapes.
5. *Swallowed by the parts:* a matched load.

*Sentence:* "'The echo never comes' is no way out for parts standing still at the edge with a grain of fixed length on the spot: one voxel out it's due after 0.21 to 0.27 s, inside the searched range. The strike needs a mirror that moves out with the edge and turns back nearly the whole band. Parts that fall in, swallow the wave, or shrink with the pace escape."

**24e. HOLDS.** The hump turns back 53.1 % at the ringing's pitch. Q heard is 3.23.
*Sentence:* "A wave that has reached the edge, no spin: under 0.35 % back (one event, first echo, same at every pitch)." With spin, slow co-turning waves come out stronger (from memory).

## Not on the list
**Parts at rest are a mirror themselves.** A chain of lossless parts at rest down to the edge, no mirror put in, nothing behind the last part (`edge.py`), turns back everything at every pitch tried, steadily late: what the search looks for. So the vacuum's own parts must fall in or swallow 99.65 %, or the search strikes them (with condition 3).

**A warning.** The search's loudest peak, 257 ms, would mean 1.3e-30 m. It is noise (ln B = -2.9).
