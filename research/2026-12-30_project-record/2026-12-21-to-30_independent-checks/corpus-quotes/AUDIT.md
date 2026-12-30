# Corpus file-and-line quotes: independent check (base 73e324b5)

## Method
- extract.py -> citations.tsv (509 rows: path:N, ranges, lists, bare `:N`, "same file:N", "lines N of").
- check.py -> results.tsv. Each quote is searched in `git show 73e324b5:path` after removing emphasis, LaTeX
  spacing and leading comment/quote markers; second pass also drops $ \ {} and case; third pass alphanumerics only.
  "..." and [..] elisions split into ordered fragments.
- ctx.py -> truncation.txt (39 quotes with a negation/hedge nearby: all read, none inverted) and noquote.txt (read).
- nearby.py -> quotes on the same note line but not attached by ":".

## Totals
| class | citations | quote strings |
|---|---|---|
| quote attached (`:N: "..."`) | 385 | 405 |
|  exact at cited line | 376 (+3 differing only by a leading #) | 394 (+3) |
|  shifted | 6 rows (2 are the second half of a two-part quote on the next line, fine; 4 off by one) | 7 |
|  text differs | 0 | 0 |
|  too short to test | - | 1 |
| quote near the citation, not attached | 29 rows | 30 (25 at line by machine, 5 confirmed by hand) |
| no quoted text | 95 rows: all lines exist | - |
| file missing | 0 | |

Hand corrections to script output:
- derivation-01-attempt-2 result:283 "lines 16,80,83,92 of that leaf" was flagged out of range; the leaf is
  chiral-mechanical-gyrotropy.md (not field-free...), and all four lines match. 41/172-173/237-238 of
  lorentz-on-srs_result also match.
- cosserat_field_3d.py backrefs (:10 :26 :52 :56) in site map §1.4 actually refer to continuous-springs-reframing.md.
- one row is a citation of a branch note (surface-pattern ruling :46, exact), one is a `:95` inside a quote.
- ":507" and ":130" twin quotes (not extracted) checked: exact.

## Findings
F1 medium  vacuum-voxel-hardware note §8 row 2 (and §3 lines 105-111). Presents resonant-lc-solitons speed->0 /
   wall-soft versus master-equation speed-up as the corpus conflicting with itself, "new in this note". The same leaf
   (blockquote above :52) says this is a ratified sector split (Q1=(B), 2026-06-15), "not a contradiction";
   master-equation.md:90 continues the quoted sentence with the same split. The note never mentions it. (The companion
   rulings note:104 does describe the two-sector split.)
F2 medium  kill-tests note §4.1. Quotes 02_baryon_sector.tex:41 "spans multiple fundamental nodes" and says
   measurement decides against it. The same line goes on to say 0.84 fm is not the size of the loops but an RMS
   scattering radius of internal strain gradients. The note never engages with that reconciliation.
F3 low  Off by one: centre-of-energy:46 (gate0_prereg :70 -> :71); bulk-and-local:341-343
   (substrate-perspective-electron :108/:111/:112 -> :109/:112/:113). The centre-of-energy note says "Quotes checked
   against their lines".
F4 low  boundary-backreaction §1.3: "The corpus says the same of itself" (Born-Infeld route excluded by light-by-light)
   quotes physics-lineage-map:331, which says SVE does not claim B-I's static prize (because of muonic hydrogen).
   The supporting row is the EMY-2017 one two rows above, not the quoted one.
F5 low  same §1.3: "the corpus's standing position is that the saturation law does not act on static Coulomb fields".
   e4 leaf :177-196 excludes the continuum static-E extrapolation at atomic scales and keeps a rescue (B-AVE) arm OPEN;
   the note does not mention it.
F6 low  vacuum-voxel §8 row 4 "engine's inertia is fixed at 1": rho is a constructor parameter with default 1.0
   (cosserat_field_3d.py:974, :1054), a spatially uniform scalar.
F7 low  centre-of-energy "The corpus refused the jitter row": the refusal is one prereg-fenced two-band row
   (factor-2 tension); electron-bound-resonator-coverage.md:61 still lists zitterbewegung as identity/consistency.
F8 low  boundary-backreaction §2.4 "the corpus has no standing derivation of why energy comes in whole units": rests on
   one chapter; corpus-wide absence not established (not checked exhaustively).

## Paraphrases that held (sample >30, read in context)
chiral gyrotropy direction error (table: 4.30e-4 x 3.83e-6 = 1.65e-9, stated "below" 1e-19: wrong way, note right);
Planck-chapter cap-of-one vs sum over n; Peierls-Nabarro; three Derrick mechanisms; lock arc closed negative, five loci;
Born-Infeld lineage quotes; form-deriving rows :85-:89, :219, :221; node-locked statements C1-C8; electron geometry fork
already flagged; sign of wave speed (two-engine, master equation); ch10 :22 vs :65 thermal vs zero point (and conflicts
list :213); muon lifetime open; compositeness open gap; mass as A1 dilatation; proton open item exists, ROUTED-TO-GRANT;
site-map twins and §1-§3 leaf lines.

## Not checked
Corpus references with no line number; section references; counts such as "169 lines in 108 files"; whether the site-map
sweep is complete; physics/arithmetic in the notes (other slices); most of the ~385 quoted citations' surrounding
argument beyond the sample and the 39 negation-flagged ones.
