"""Rows of waves that carry all of light's line by themselves and make the electron light as well. Line Q932.

A row has N waves a port on each side. Its steps are 0.9 S hop in all, and R times as strong for the one hand as for the other. The dial `tied` of
../ohms/oh_load.py is set so that light runs as fast as the electron. Then N follows from light's line at the voxel's level, 1/alpha = 113.40 for a spacing of
3.5e-29 m, and R is set so that the loss over the row, N ln R, is the one from the coat's 174 GeV down to the electron's 0.511 MeV, 12.739 nepers.

ol_rows.py S [MORE]     MORE as in oh_load.py: wound unless given.     Writes out/rows_S_MORE.json."""
import json, math, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "ohms")]
from oh_load import settle                                   # noqa: E402

LINE, LOSS = 113.40, 12.739

if __name__ == "__main__":
    s, more, start = float(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else "wound", time.time()
    tried, x = [], 12.739 / float(sys.argv[3])               # the third number: a first guess for N
    for _ in range(8):
        w = settle(more, s, math.exp(x), LINE)
        tried.append({"R": math.exp(x), "tied": w["tied"], "waves a side": w["waves a side"], "nepers": w["nepers over the row"], "one": w["one"], "ends": w["ends"]})
        print(tried[-1], round(time.time() - start), flush=True)
        if abs(w["nepers over the row"] / LOSS - 1) < 3e-3:
            break
        x *= LOSS / w["nepers over the row"]                 # N hardly changes with R
    out = {"found": tried[-1] | {"share of the other hand in a step": 1 / (1 + tried[-1]["R"])}, "tried": tried, "seconds": round(time.time() - start, 1)}
    json.dump(out, open(os.path.join(HERE, "out", f"rows_{sys.argv[1]}_{more}.json"), "w"), indent=1)
