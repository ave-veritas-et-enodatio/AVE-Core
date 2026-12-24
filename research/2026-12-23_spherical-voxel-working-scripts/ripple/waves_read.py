import json, sys, numpy as np
from scipy.optimize import brentq
d = sys.argv[1]; pi = np.pi; al = 1 / 137.035999
def root(om, y):                                                      # where y (falling) passes nought, in the rate squared
    s = np.array(om) ** 2; y = np.array(y); k = np.where((y[:-1] > 0) & (y[1:] <= 0))[0]
    return None if len(k) == 0 else float(np.sqrt(s[k[0]] + (s[k[0] + 1] - s[k[0]]) * y[k[0]] / (y[k[0]] - y[k[0] + 1])))
rows = []
for t in ("t2", "1", "2", "3", "1c", "4"):
    r = json.load(open(f"{d}/waves_{t}.json")); L = np.array(r["settled"]["all contacts answer"]["lowest_by_rate"]); q = r["settled"]["all contacts answer"]["rates_over_twice"]; o = r["first"]["one pattern"]; s = np.log(1 / r["m"])
    rows.append(dict(m=r["m"], side=r["side"], one_over_g=r["one_over_g"], left_at_twice_over_m2=o["left_at_twice"] / r["m"] ** 2, strength_one_pattern=o["rate_over_twice"], strength_all=root(q, L[:, 3]), direction_one=r["first"]["direction waves, one space"]["rate_over_rest_rate"][0], direction_all=[2 * root(q, L[:, i]) for i in range(3)], Z=o["slope_at_rest"], Z_twice=o["slope_at_twice"], Z_times_pi2_minus_log=o["slope_at_rest"] * pi ** 2 - s, Zt_times_pi2_minus_log=o["slope_at_twice"] * pi ** 2 - s)); print(rows[-1])
json.dump(rows, open(f"{d}/waves_read.json", "w"), indent=1)
