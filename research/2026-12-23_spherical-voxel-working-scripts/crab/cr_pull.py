"""What the electron's weight does to its pace at the corners of Kelvin's foam (for Q2752): test 7 had it for foams without order only.

E^2 = E0^2 + k^2 [1 + p E0 s - b (ks)^2], s the side of a cube with a corner's room. Same program as test 7 (handoff/ho_next.py). Writes out/pull.json."""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "handoff"))
import ho_next as hx                                                                                          # noqa: E402

if __name__ == "__main__":
    out = {f"{kind} {vox}": hx.weight((kind, vox, 0)) for kind, vox in (("kelvin", 16), ("kelvin", 54), ("evened", 64))}
    for k, r in out.items():
        print(k, r, flush=True)
    json.dump(out, open(os.path.join(HERE, "out", "pull.json"), "w"), indent=1)
