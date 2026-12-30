# alpha-packing-history

Check scripts for the report "α from a packing fraction: what the AVE-Core history holds" (2026-12-22).

- `recompute.py`: recomputes every number quoted in the report from CODATA 2022 constants. Its output is in `recompute_output.txt`.
- `locate.py`, `locate2.py`: locate each cited archive passage (commit, file, line) by pattern. They expect a text-only copy of the archive history at `/home/user/parent-archive/parent.git` and an AVE-Core clone at `/home/user/ave-veritas-et-enodatio/ave-core`. Those copies lived in one session's container and are not kept here. The archive itself is `~/Applied-Vacuum-Engineering` on Grant's own machine.

No script from AVE-Core or the archive was run to produce the report.
