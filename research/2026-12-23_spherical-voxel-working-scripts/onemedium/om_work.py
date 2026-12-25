"""Works the fixed lines on the four-port net. Usage: om_work.py a <R> [<R> ...] (Spec A) | l <R> <weight> (Spec A, inertia and magnet) | b <A> [<A> ...] (Spec B). Writes a_<R>.json, list_<R>_<weight>.json, b_<A>.json here."""
import json, os, sys, time
import numpy as np, scipy.sparse as sp
HERE = os.path.dirname(os.path.abspath(__file__))


def spec_a(R):
    from om_ends import Ends, Worked, TZ, HOLD, PAIR, RUN, LEFT, RIGHT, USUAL, cost
    s = Ends(R); out = {"grains in a radius": R}; t0 = time.time()
    brief = lambda w, sh: {"share": sh, "signed levels, each up and down": (w.e[:4] * w.R).tolist(), "weight": float(w.e[:2].mean() * w.R), "next": float(abs(w.e[2]) * w.R)}
    def at(sh): c = s.at_share(sh) if abs(sh - .5) > 1e-12 else 0.; return Worked(s, s.side(c)), s.share(c)
    def slope(w, sh):                                                                             # weight for each unit of share, to first order in a small move of the boundary
        y = np.linalg.qr(w.u[:, :2])[0]; d = 2e-3; f1, f0 = s.side(s.at_share(sh + d)), s.side(s.at_share(sh - d)); dB = s.half(f1)[0] - s.half(f0)[0]
        return float(np.trace(y.conj().T @ (w.T @ (dB @ y))).real / 2 * w.R / (s.share(s.at_share(sh + d)) - s.share(s.at_share(sh - d))))
    w, sh = at(.5); out["equal shares"] = brief(w, sh); k = slope(w, .5); sh0 = .5 - w.e[:2].mean() * w.R / k
    for _ in range(3):                                                                            # to the balance
        w, sh = at(sh0); m = w.e[:2].mean() * w.R
        if abs(m) < 1e-6: break
        k = slope(w, sh0); sh0 -= m / k
    out["balance"] = {**brief(w, sh), "weight for each unit of share there": slope(w, sh0)}; print(R, "balance", out, round(time.time() - t0), flush=True)
    if R in (5, 7):                                                                               # what each strength does, alone, to first order; and one of them by a finite change
        y = np.linalg.qr(w.u[:, :2])[0]; f = s.side(s.at_share(sh0)); base = {"Kv": cost(-.5, 6., 3.), "Kg": cost(.5, 6., 3.)}; h = 1e-4; dial = {}
        def B(**ch): q = Ends(R, **ch); r, a, b = q.half(f); return r + sum(a) + sum(b)
        for name in ("M", "D", "LW", "Kv", "Kg", "stretch"):
            up, dn = dict(base), dict(base)
            if name == "stretch": up[name], dn[name] = -h, h
            else: v = {**USUAL, **base}[name]; up[name], dn[name] = v * (1 + h), v * (1 - h)
            dB = (B(**up) - B(**dn)) / (2 * h); dial[name] = float(np.trace(y.conj().T @ (w.T @ (dB @ y))).real / 2 * w.R)
        out["what each strength does to the weight, v/R for each factor e"] = dial
    for sg in (1, -1): w2, sh2 = at(sh0 + .03 * sg); out["0.03 %s the balance" % ("above" if sg > 0 else "below")] = {**brief(w2, sh2), "weight for each unit of share": float((w2.e[:2].mean() * w2.R) / (sh2 - sh0))}
    json.dump(out, open(os.path.join(HERE, "a_%d.json" % R), "w"), indent=1); print(R, "done", round(time.time() - t0), json.dumps(out), flush=True); return out


def listed(R, want):
    """Inertia and magnet at one weight, in v/R, on one side of the balance or the other."""
    from om_ends import Ends, Worked
    s = Ends(R); o = json.load(open(os.path.join(HERE, "a_%d.json" % R))); sh0, k = o["balance"]["share"], o["balance"]["weight for each unit of share there"]
    r = Worked(s, s.side(s.at_share(sh0 + want / k))).electron(); json.dump(r, open(os.path.join(HERE, "list_%d_%g.json" % (R, want)), "w"), indent=1); print(want, json.dumps(r), flush=True)


def spec_b(A):
    from om_slip import Slipped, Worked
    g = .5; s = Slipped(A, g); f = s.side(0.); out = {"grains in a radius": A / 4, "strength": g, "equal shares": {}}
    for name, gg, p in (("as it is", g, (1, 1, 1)), ("strength 1 per cent more", 1.01 * g, (1, 1, 1)), ("steps along one axis 1 per cent weaker", g, (.99, 1, 1)), ("both", 1.01 * g, (.99, 1, 1))):
        w = Worked(s, f, gg, p); out["equal shares"][name] = {"weight": w.weight(), "next": float(abs(w.e[8]) * w.R)}
    c = s.at_share(.48); f = s.side(c); base = Worked(s, f).weight(); out["share 0.48"] = {"weight": base, "share": s.share(c)}
    for name, gg, p in (("strength", 1.01 * g, (1, 1, 1)), ("steps along one axis", g, (1.01, 1, 1))): out["share 0.48"]["share of change over share of change, " + name] = (Worked(s, f, gg, p).weight() / base - 1) / .01
    per = base / abs(.5 - s.share(c))
    for want in (.05, .025):
        sh = .5 - want / per
        for _ in range(4): c = s.at_share(sh); m = Worked(s, s.side(c)).weight(); sh = .5 - (.5 - sh) * want / m
        out["weight %g" % want] = {"share": s.share(s.at_share(sh)), **Worked(s, s.side(s.at_share(sh))).electron()}
    json.dump(out, open(os.path.join(HERE, "b_%d.json" % A), "w"), indent=1); print(A, json.dumps(out), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "l": listed(int(sys.argv[2]), float(sys.argv[3]))
    else:
        for x in sys.argv[2:]: {"a": spec_a, "b": spec_b}[sys.argv[1]](int(x))
