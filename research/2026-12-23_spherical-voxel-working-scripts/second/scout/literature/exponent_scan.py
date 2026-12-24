# Whole-number exponent laws with the base fitted to the muon: does the tau come out within 1 per cent?
# linear:   ln m_k = const - s*n_k      -> ln(tau/e)/ln(mu/e) = (ne-nt)/(ne-nm)
# gaussian: ln m_k = const - a*n_k^2    -> ratio = (ne^2-nt^2)/(ne^2-nm^2)
from math import log, exp
Rmu = 206.7682827
for Rt, lab in ((3477.23, "measured rest rates"), (3573.0, "grain-level links (QED log taken out, about 210.5 and 3573)")):
    Rm = Rmu if lab.startswith("measured") else 210.5
    L, Lt = log(Rm), log(Rt)
    print(lab, " target ratio of logs", Lt/L)
    for name, f in (("linear", lambda n: n), ("gaussian", lambda n: n*n)):
        hits = []; best = None
        for ne in range(1, 13):
            for nm in range(0, ne):
                for nt in range(0, nm):
                    x = (f(ne)-f(nt))/(f(ne)-f(nm))
                    tau = exp(L*x)
                    dev = tau/Rt-1
                    if best is None or abs(dev) < abs(best[0]): best = (dev, ne, nm, nt, x)
                    if abs(dev) < 0.01: hits.append((ne, nm, nt, round(x,5), round(100*dev,3)))
        print("  ", name, "n<=12: triples within 1%:", hits[:12], "count", len(hits), " best:", best)
        small = None
        for ne in range(1, 7):
            for nm in range(0, ne):
                for nt in range(0, nm):
                    x = (f(ne)-f(nt))/(f(ne)-f(nm)); dev = exp(L*x)/Rt-1
                    if small is None or abs(dev) < abs(small[0]): small = (dev, ne, nm, nt, x)
        print("     best with n<=6:", small)
