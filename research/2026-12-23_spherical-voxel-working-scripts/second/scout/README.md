# Scouting scripts for the second-state step (kept as declared; not checked)

These scripts were written and run by three independent scouting passes on 2026-12-23,
23:21Z to 23:57Z, before the test note of this step was fixed. The test note declares
what they found (its section 4). They are kept here so that the declaration can be
checked. None has been audited; no figure in the result note rests on them. The lines of
the test note are worked afresh by scripts in the folder above this one that do not
read these.

- `lattice/`: simple cubic with one state on a sphere and with the two-state unit;
  diamond with a unit that turns at each corner; face-centred; a third of a turn on
  simple cubic; arithmetic of light's dressing.
- `circuits/`: simple cubic links by reach and by reversal; kept shifts; crude static
  sums for light's spread on a contact; closed forms; a count of whole-number forms.
- `literature/`: arithmetic on published forms; a scan of whole-number exponents; the
  coupling at the grain.

They need numpy; some need scipy or mpmath.
