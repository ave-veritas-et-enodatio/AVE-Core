"""Q2006, the powers from ho_long_*.json."""
import json

import numpy as np

import ho_common as h

rows = np.array([r for p in range(3) for r in json.loads((h.HERE / f"ho_long_{p}.json").read_text())])
Ns = np.unique(rows[:, 0])
rms = lambda x: np.sqrt((x**2).mean())                              # noqa: E731
tab = np.array([(N, *(rms(rows[rows[:, 0] == N, c]) for c in (3, 4, 5)), (rows[:, 0] == N).sum()) for N in Ns])
print("bubbles, a swap (lines and rings together), its lines alone, a plain dent, how many")
for t in tab:
    print("  " + "  ".join(f"{x:10.4g}" for x in t))
med = np.array([np.median(rows[rows[:, 0] == N, 3]) for N in Ns])
fit = lambda y: np.polyfit(np.log(tab[:, 0]), np.log(y), 1)[0]      # noqa: E731
rng = np.random.default_rng(0)
boot = []
for _ in range(400):
    y = [rms(rng.choice(rows[rows[:, 0] == N, 3], (rows[:, 0] == N).sum())) for N in Ns]
    boot.append(fit(np.array(y)))
print(f"power of the number of bubbles: a swap {fit(tab[:, 1]):.3f} +- {np.std(boot):.3f} (by medians {fit(med):.3f}), "
      f"its lines alone {fit(tab[:, 2]):.3f}, a plain dent {fit(tab[:, 3]):.3f}")
h.save("ho_long_fit.json", dict(table=tab, power=fit(tab[:, 1]), spread=np.std(boot), median=fit(med), dent=fit(tab[:, 3])))
