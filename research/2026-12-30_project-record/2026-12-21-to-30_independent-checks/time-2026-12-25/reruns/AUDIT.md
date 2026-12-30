# Reruns of the beats and flashes scripts, and check of results/time.md

Python 3.13.18, numpy 2.5.3, scipy 1.18.1, one thread, one process at a time, about 20 min machine time.
Copies in WORK/rerun, untouched copy in WORK/saved, new outputs in WORK/out, repeats in WORK/weighed.

## Set 1: beats
| script | rerun | against saved |
|---|---|---|
| be_bundle.py | yes | identical |
| be_rates.py | yes | identical |
| be_foam.py 1, 2, 3 | yes | identical (all three) |
| be_picture.py | no (picture) | - |

## Set 2: flashes
| script | rerun | against saved |
|---|---|---|
| fl_level.py | yes | identical |
| fl_kick.py (on saved JSON and on rerun JSON) | yes | identical both times |
| fl_equal.py | yes | identical |
| fl_two.py plain 1, 2, 3 | yes | identical but for run time; JSON byte-identical |
| fl_four.py 8 {0, 0.8} {1,2,3} | yes | identical but for run time; JSON byte-identical |
| fl_two.py weighed 1, 2, 3 | yes, 3 times each | NOT fixed by the seed: stops after 80 s of wall clock |

Weighed, saved + 3 reruns: rounds 750 to 1133 (in JSON "rounds kept"/output "rounds"), later level -45.3 to -45.4, "taken" 0.85
and start level identical. JSON values move by up to about 1 per cent. The wave number where R = 0.5 (my interpolation,
10 to 30 bins, k times pi/4): weighed 2.90 to 2.96, unweighed 3.04 to 3.10, stable over all runs.

syncing/ (not one of the sets): sy_added.py identical. sy_rerun.py, which holds the source of "1.5 parts in 10,000", did not
run: it imports ../mirror/mi_clock.py, which is not among the three folders.

## Frozen lines and verdicts
All 16 quoted "Frozen" lines are word for word those of preregs/time.md and preregs/flash.md (checked by script).
Count 14 hold, 2 fail (Q2036, Q2044) agrees.

| line | verdict | numbers agree clause by clause? | could it have failed? |
|---|---|---|---|
| Q2029 | holds | yes: 0.978-0.983; half at 3.29 and 3.65; 0.01-0.02 near 10 | yes |
| Q2030 | holds | yes: -9.5 to -10.6 | yes in size |
| Q2031 | holds | yes (within 1 in 100); quoted "3 in 10,000" is 4.5 in 10,000 | yes |
| Q2032 | holds | yes, but 2.9 / 3.1 are printed by no script | yes |
| Q2033 | holds | yes | no (standard) |
| Q2034 | holds | yes | only as a check of hand algebra |
| Q2035 | holds | yes: 2.45e-27 m, ratio 1.82e5 | little (arithmetic on Q2034) |
| Q2036 | fails | last clause 1.956 < 2; the "one more level" clause is also not as worded (75.9 per cent merged, disclosed) | yes, did |
| Q2037 | holds | yes: 164.9/190.4/228.3, 223.7/257.6/308.2, 1.35e-32 | little (arithmetic) |
| Q2038 | holds | yes: 661/763/914/367; first clause by head | no: the 3-beat threshold is put in |
| Q2039 | holds | yes: 0.577349-0.577350, 0.499999-0.500000 | little (published values) |
| Q2040 | holds | yes at 200 voxels; at 20 voxels off by 4.9 in 100 (disclosed) | the c^2 clause no (identity); grain size yes |
| Q2041 | holds | yes: worst 1.3e-4; "square of wave number" in no output | no (identity or close) |
| Q2042 | holds | yes: 78.7, g=3; last clause is only a printed sentence | no (identity or close) |
| Q2043 | holds | yes: 1.2256, 2.30; "pulls to one spacing" is by symmetry, not printed | the ratio yes; the stationary point no |
| Q2044 | fails first clause | yes: sum of sines 0.994; 2.7e-32; 6.4e-37 | the slow-light clause yes (was found after) ; the bundle bound yes in size |

## Figures of sections 1, 2, 5, 6, 7 that differ or are not in a saved output
| sev | where | said | found |
|---|---|---|---|
| medium | s8 Q2032 | 2.9 against 3.1 | printed nowhere; reproducible from the JSON by interpolation |
| medium | s7(e) | 100 in 100 "from 1.75 beat times on, within 4" | 3D data stop at 1.75; 1D wave 2.00 reads 1.043, 1.050 at 1.875, 2.125 |
| medium | s8 Q2041 | what is left goes with the square of the wave number | be_foam uses only 0.01; my k = .01/.02/.04 copy confirms it |
| low | s8 Q2031 | within 3 in 10,000 | JSON: 4.5e-4 (seed 3, 2.25 beat times) |
| low | s5 | proton "some 50 times smaller" than iron | 43 to 44 times |
| low | s7(e) | "only 35 in 100" | 35 (strewn anyhow), 37 (evened out) |
| note | s5 vs s8 | iron 8e-37 m vs 6e-37 m | loosest vs strictest direction of the same bound (be_bundle, fl_level) |

No script, arithmetic reproduces: 354 days (353.8), 207 ns (207.4), 903 J (903.3), 316,000 J (316,153).
Traced to syncing outputs: 2.0 beats a voxel (sy_added), 1.5e-4 and, with 2.5e-20, "16 powers" (sy_rerun_output).
Everything else in sections 1, 2, 5, 6, 7 matches a saved output.
Published comparison "for a proton the limit is the same (Gagnon and Moore)": abstract only opened; figure not confirmed.
