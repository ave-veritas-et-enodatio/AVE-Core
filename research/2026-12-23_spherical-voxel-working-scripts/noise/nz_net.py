"""Q863 to Q865: one electron at rest on two cubic nets, with its own field to first order. Writes out/net_keeps.json or out/net_turns.json. Usage: nz_net.py keeps|turns
keeps: the halves are kept apart by the net (r = 0). turns: every hop turns a whole share (r = 1). m is the electron's weight at rest in hops: 1/m hops make its own length."""
import json, math, os, sys, time
from nz_core import *

HERE = os.path.dirname(os.path.abspath(__file__)); AL = 1 / 137.035999; E2 = 4 * math.pi * AL; A0 = AL / 2 / math.pi

if __name__ == "__main__":
    which = sys.argv[1]; r = {"keeps": 0., "turns": 1.}[which]; path = os.path.join(HERE, "out", "net_%s.json" % which); out = {}
    for m, nx, ny, ways in ((.4, 40, 8, "FC"), (.2, 40, 8, "FC"), (.1, 40, 8, "FC"), (.05, 44, 8, "FC"), (.05, 60, 12, "F"), (.025, 48, 8, "FC"), (.02, 48, 8, "FC"), (.01, 52, 8, "FC"), (.01, 72, 12, "F"), (.005, 56, 8, "FC"), (.002, 60, 8, "FC"), (.001, 64, 8, "FC"), (1e-4, 72, 8, "FC"), (1e-5, 80, 8, "F")):
        t = time.time(); k, w = net_points(m, nx, ny)
        for g in ways:
            parts = total(k, w, m, r, False, g); d = add(parts); o = on_net(d, m, r)
            row = {"hops to the own length": 1 / m, "points": len(k), "excess over alpha/2pi": o["excess"] * E2 / A0, "speed squared less one": o["speed squared"] * E2, "energy at rest added, in units 1/hop": d["up"] * E2, "the same over m": d["up"] * E2 / m,
                   "parts of the energy at rest over m": {q: x["up"] * E2 / m for q, x in parts.items()}, "largest number that should be nought": d["left over"]}
            if r == 0: row["added"] = {q: x * E2 for q, x in read(d, m).items()}
            out["m=%g way=%s nx=%d ny=%d" % (m, g, nx, ny)] = row; print("m=%g %s nx=%d ny=%d" % (m, g, nx, ny), "excess/(a/2pi) %.9f  v^2-1 %.9f  rest %.9f" % (row["excess over alpha/2pi"], row["speed squared less one"], row["energy at rest added, in units 1/hop"]), "%.0fs" % (time.time() - t), flush=True)
        json.dump(out, open(path, "w"), indent=1)
