"""What holds the background: fixed lines Q1 to Q4 and Q6 of the test note (Q5 is in background_search.py).
Usage: background_tests.py <folder holding cp_bloch.py> <path of hands_tests.py> <path of link_tests.py> <out json>
Sums over wave vectors of the levels of small fixed matrices. Nothing is stepped in time. Hop t = 1; lengths in d."""
import sys, json, itertools, time
import numpy as np
CP, HT, LT, OUT = sys.argv[1:5]
sys.argv = [sys.argv[0], CP, HT, OUT]
exec(compile(open(LT).read().split("# ================================================================== simple cubic and diamond")[0], "link_definitions", "exec"), globals())
res = {}
ALPHA = 1 / 137.035999

def levels(net2, amp, N, shift=0.5):
    """all levels on a grid of N^3 wave vectors over the zone of the doubled cell, moved off the symmetric places"""
    g = (np.arange(N) + shift) / N
    F = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3); K = F @ net2.G
    S, B, D, n = net2.hS, net2.hB, net2.hT, net2.n; out_ = []
    for part in np.array_split(K, max(1, len(K) // 4096)):
        ph = amp[None, :] * np.exp(1j * (part @ D.T)); M = np.zeros((len(part), n, n), complex)
        for h in range(len(S)): M[:, S[h], B[h]] += ph[:, h]
        out_.append(np.linalg.eigvalsh(M))
    return np.concatenate(out_)
def sea(E, share):
    """energy for each sphere of the sea that fills the lowest share of all levels, and the least jump at its top"""
    e = np.sort(E.ravel()); m = share * len(e); assert abs(m - round(m)) < 1e-9; m = int(round(m))
    return float(e[:m].sum() / E.shape[0] / E.shape[1]), float(e[m] - e[m - 1])

def patterns(name, share, grids):
    net = nets[name]; L = 3
    while not find_rings(net, L): L += 1
    nk = len(find_rings(net, L)); rows = []
    for bits in itertools.product((0, 1), repeat=nk):
        try: net2, offs, sign, nr, L2 = lay_sign(net, bits)
        except AssertionError: continue
        es = [sea(levels(net2, sign.astype(complex), N), share) for N in grids]
        rows.append(dict(half_turn_kinds=list(bits), number_of_half_turn_kinds=int(sum(bits)), sea_energy_per_sphere=[e[0] for e in es], jump_at_the_top=es[-1][1]))
    rows.sort(key=lambda r: r["sea_energy_per_sphere"][-1])
    log(name, "ring length", L, "kinds", nk, "patterns", len(rows))
    for r in rows: log("   ", r["half_turn_kinds"], np.round(r["sea_energy_per_sphere"], 6), "jump %.4f" % r["jump_at_the_top"])
    return dict(ring_length=L, kinds=nk, rings_per_sphere=nk / net.n, share=share, grids=list(grids), rows=rows)

# ---- Q1, Q2, Q3
res["Q1"] = patterns("simple cubic", 0.5, (16, 24, 32))
res["Q2"] = patterns("diamond", 0.25, (12, 16, 24))
res["Q3"] = patterns("srs", 0.5, (8, 10, 12))
def of(r, k): return [x for x in r["rows"] if x["number_of_half_turn_kinds"] == k]
r = res["Q1"]; e0 = of(r, 0)[0]["sea_energy_per_sphere"][-1]; e1 = of(r, 3)[0]["sea_energy_per_sphere"][-1]
r["gain_per_sphere"] = e0 - e1; r["gain_per_ring"] = (e0 - e1) / 3
r["holds"] = bool(r["rows"][0]["number_of_half_turn_kinds"] == 3 and 0.05 < r["gain_per_ring"] < 0.08)
r = res["Q2"]; r["least"] = r["rows"][0]["half_turn_kinds"]; r["holds"] = bool(r["rows"][0]["number_of_half_turn_kinds"] == 4)
r["gain_of_all_half_over_none_per_ring"] = (of(r, 0)[0]["sea_energy_per_sphere"][-1] - of(r, 4)[0]["sea_energy_per_sphere"][-1]) / r["rings_per_sphere"] if of(r, 4) else None
r = res["Q3"]; r["least"] = r["rows"][0]["half_turn_kinds"]; r["holds"] = bool(r["rows"][0]["number_of_half_turn_kinds"] == 0 and len(r["rows"]) == 8)
log("Q1", res["Q1"]["holds"], res["Q1"]["gain_per_sphere"], res["Q1"]["gain_per_ring"], "Q2", res["Q2"]["holds"], res["Q2"]["least"], res["Q2"]["gain_of_all_half_over_none_per_ring"], "Q3", res["Q3"]["holds"])

# ---- Q4
kap = 1 / (4 * np.pi * ALPHA); q4 = {}
for nm_, fac, hop, gain in (("simple cubic", 1.0, 0.5, res["Q1"]["gain_per_ring"]), ("diamond", 0.4330, 0.8660, res["Q2"]["gain_of_all_half_over_none_per_ring"])):
    for law, price in (("cosine", 2 * kap * fac), ("straight", kap * fac * np.pi ** 2 / 2)):
        g_ = gain * hop; q4[nm_ + ", " + law] = dict(price_hbarc_over_d=price, gain_hbarc_over_d=g_, price_over_gain=price / g_, alpha_at_which_they_match=ALPHA * price / g_)
        log("Q4", nm_, law, q4[nm_ + ", " + law])
res["Q4"] = dict(rows=q4, holds=bool(all(v["price_over_gain"] > 100 and v["alpha_at_which_they_match"] > 1 for k, v in q4.items() if k.startswith("simple"))))

# ---- Q6
net2, offs, sign, nr, L2 = lay_sign(nets["simple cubic"], (1, 1, 1)); col = net2.B[net2.hS]
along = np.abs(net2.hV[:, 0]) > 0.5
mid = col[:, 0] + 0.5 * net2.hV[:, 0]; alt = np.where(along, np.where(np.round(mid - 0.5).astype(int) % 2 == 0, 1.0, -1.0), 0.0)
C = {}
for N in (24, 36):
    e0 = sea(levels(net2, sign.astype(complex), N), 0.5)[0]
    for x in (0.05, 0.02): C["N=%d, x=%.2f" % (N, x)] = (e0 - sea(levels(net2, sign * (1 + x * alt) + 0j, N), 0.5)[0]) / x ** 2
v = np.array(list(C.values())); res["Q6"] = dict(C_hops_per_contact_of_the_axis=C, spread=float(np.ptp(v) / v.mean()), holds=bool(np.ptp(v) / v.mean() < 0.02))
log("Q6", res["Q6"])
json.dump(res, open(OUT, "w"), indent=1); log("written")
