"""Does the law of refinement agree with published simulation numbers for three-phase color?

The law: a box that leaks at most 1 per cent still does so when its grid is made up to twice as fine
and the number of steps along each side is doubled.  In a world of numbers that means: the size in
meters at which a box starts to pass must not grow when the grid is made finer.

Input   arXiv 2007.06422, tables 1 and 7 to 13: string tension and glueball masses, in grid units, at
        eight couplings between 5.69 and 6.50, for Wilson's action, the one in the Lean files.
Model   the box holds a thin gas of those glueballs, each with the grid's own momenta and dispersion
        (4 sinh^2(E/2) = 4 sinh^2(m/2) + sum 4 sin^2(p/2)), and color lines wound once round the box
        (Nambu-Goto energies).  D = 1 - Z(2L)/Z(L)^2 in a box 2L wide.
Evidence, not proof: masses come from simulations and the thin gas leaves out the pull between glueballs.
"""
import math
from itertools import product

A1, A2, E, T = 1, 1, 2, 3
beta = [5.6924, 5.80, 5.8941, 5.99, 6.0625, 6.235, 6.3380, 6.50]
rs   = [0.3999, 0.31666, 0.26118, 0.21982, 0.19472, 0.15003, 0.12928, 0.10383]
# (weight of the cubic representation, mass in grid units); the states that matter below 1 per cent
M = {
 5.8941: [(A1,.7991),(A1,1.345),(A1,1.72),(A1,1.83),(A2,1.933),(E,1.280),(E,1.747),(E,1.814),(E,1.976),(T,1.924),(T,1.976),
          (T,1.276),(T,1.796),(T,1.913),(T,1.988),(A1,1.440),(A1,1.98),(E,1.661),(E,2.07),(T,2.20),(T,2.17),(T,1.669),(T,2.05),
          (A2,1.95),(E,2.27),(T,1.591),(T,1.86),(T,2.05),(T,1.907),(T,2.14),(A2,2.10),(E,2.22),(T,2.07),(T,2.22),(T,2.18)],
 5.99:   [(A1,.7045),(A1,1.234),(A1,1.543),(A1,1.651),(A2,1.674),(A2,1.79),(E,1.082),(E,1.490),(E,1.611),(E,1.627),(T,1.713),(T,1.715),
          (T,1.083),(T,1.459),(T,1.669),(T,1.657),(T,1.756),(A1,1.169),(A1,1.69),(E,1.442),(E,1.790),(T,1.983),(T,2.02),(T,1.411),(T,1.767),(T,1.849),
          (A2,1.601),(A2,1.88),(E,1.904),(T,1.345),(T,1.634),(T,1.736),(T,1.94),(T,1.597),(T,1.871),(T,1.90),(A2,2.00),(E,1.771),(E,2.02),(T,1.747),(T,2.09),(T,1.792),(T,1.935)],
 6.0625: [(A1,.6365),(A1,1.111),(A1,1.384),(A1,1.467),(A2,1.476),(A2,1.649),(E,.9623),(E,1.298),(E,1.432),(E,1.465),(E,1.514),(T,1.518),(T,1.54),(T,1.74),
          (T,.948),(T,1.335),(T,1.487),(T,1.482),(T,1.567),(A1,1.001),(A1,1.419),(E,1.213),(E,1.60),(T,1.689),(T,1.727),(T,1.754),(T,1.270),(T,1.575),(T,1.56),
          (A2,1.433),(A2,1.68),(E,1.710),(T,1.194),(T,1.435),(T,1.547),(T,1.695),(T,1.418),(T,1.701),(T,1.656),(A2,1.667),(E,1.558),(E,1.824),(T,1.588),(T,1.81),(T,1.47),(T,1.58)],
 6.235:  [(A1,.4969),(A1,.8626),(A1,1.096),(A1,1.134),(A2,1.082),(A2,1.25),(E,.7342),(E,1.013),(E,1.067),(E,1.122),(E,1.206),(T,1.148),(T,1.137),(T,1.407),
          (T,.7374),(T,1.0247),(T,1.096),(T,1.152),(T,1.145),(A1,.781),(A1,1.132),(E,.926),(E,1.249),(T,1.226),(T,1.302),(T,1.337),(T,.962),(T,1.219),(T,1.233),
          (A2,1.095),(A2,1.307),(E,1.306),(T,.897),(T,1.071),(T,1.169),(T,1.307),(T,1.087),(T,1.258),(T,1.333),(A2,1.340),(E,1.186),(E,1.38),(T,1.163),(T,1.305),(T,1.200),(T,1.283)],
 6.3380: [(A1,.4276),(A1,.7452),(A1,.9386),(A1,.939),(A2,.992),(A2,1.084),(E,.6356),(E,.8634),(E,.934),(E,.961),(E,.967),(T,.995),(T,.995),(T,1.263),
          (T,.6369),(T,.8856),(T,.963),(T,.968),(T,.974),(A1,.688),(A1,.956),(E,.8099),(E,1.061),(T,1.108),(T,1.119),(T,1.110),(T,.8207),(T,1.031),(T,1.169),
          (A2,.963),(A2,1.161),(E,1.111),(T,.7797),(T,.923),(T,1.020),(T,1.158),(T,.952),(T,1.131),(T,1.157),(A2,1.140),(E,1.008),(E,1.193),(T,1.062),(T,1.165),(T,1.056),(T,1.110)],
 6.50:   [(A1,.3474),(A1,.6036),(A1,.7629),(A1,.768),(A2,.795),(A2,.894),(E,.5054),(E,.6971),(E,.779),(E,.785),(E,.810),(T,.813),(T,.806),(T,.943),
          (T,.5057),(T,.6959),(T,.8083),(T,.806),(T,.859),(A1,.5568),(A1,.761),(E,.657),(E,.837),(T,.894),(T,.914),(T,.910),(T,.6638),(T,.840),(T,.939),
          (A2,.763),(A2,.913),(E,.916),(T,.636),(T,.758),(T,.811),(T,.911),(T,.734),(T,.897),(T,.921),(A2,.915),(E,.839),(E,.975),(T,.859),(T,.987),(T,.854),(T,.945)],
}
def fill(b, r, measured, like):       # states not measured at b: same ratio to sqrt(sigma) as at the next coupling
    scale = r/rs[beta.index(like)]; ms = M[like][:]
    out = []
    for w, m in ms:
        out.append((w, m*scale))
    for i, m in measured.items(): out[i] = (out[i][0], m)
    return out
M[5.80]   = fill(5.80, .31666, {0:.908, 1:1.632, 2:1.94, 5:1.550, 6:2.09, 11:1.586, 15:1.764, 17:2.09, 21:2.03, 25:1.938}, 5.8941)
M[5.6924] = fill(5.6924, .3999, {0:.987, 1:1.89, 5:1.95, 11:2.02, 15:2.36}, 5.8941)

def modes3(n):
    c = {}
    for k in product(range(-n//2+1, n//2+1), repeat=3):
        s = round(sum(math.sin(math.pi*i/n)**2 for i in k), 12); c[s] = c.get(s, 0)+1
    return sorted(c.items())
def modes2(n):
    c = {}
    for k in product(range(-n//2+1, n//2+1), repeat=2):
        s = round(sum(math.sin(math.pi*i/n)**2 for i in k), 12); c[s] = c.get(s, 0)+1
    return sorted(c.items())
C3, C2 = {}, {}
def logZ(t, n, b):
    """time extent t, cross-section n^3 (all in grid steps)"""
    s3 = C3.setdefault(n, modes3(n)); s2 = C2.setdefault(n, modes2(n)); r = rs[beta.index(b)]; tot = 0.0
    for g, m in M[b]:
        a = math.sinh(m/2)**2
        for s, c in s3:
            w = math.exp(-2*t*math.asinh(math.sqrt(a+s)))
            if w < 1e-13: break
            tot -= g*c*math.log1p(-w)
    x = n*r
    for N, deg in ((0, 1), (2, 4)):
        e2 = x*x + 8*math.pi*(N/2-1/12)
        if e2 <= 0: return float('nan')
        a = math.sinh(r*math.sqrt(e2)/2)**2
        for s, c in s2:
            w = math.exp(-2*t*math.asinh(math.sqrt(a+s)))
            if w < 1e-13: break
            tot -= 6*deg*c*math.log1p(-w)
    return tot
def D(L, b): return 1-math.exp(logZ(2*L, 2*L, b)-2*logZ(L, 2*L, b))

if __name__ == "__main__":
    print("beta     step*sqrt(sigma)   first even box at 1%   size at which D = 1% (units 1/sqrt(sigma))")
    X, EV = {}, {}
    for b, r in zip(beta, rs):
        Ls = [L for L in range(3, 34) if 1.7 < L*r < 4.3]
        d = {L: D(L, b) for L in Ls}
        for p, q in zip(Ls, Ls[1:]):
            if d[p] > .01 >= d[q]:
                y = p + (math.log(d[p])-math.log(.01))/(math.log(d[p])-math.log(d[q])); break
        X[b] = y*r
        ev = min(L for L in Ls if L % 2 == 0 and d[L] <= .01); EV[b] = ev
        print("%.4f   %.4f             %2d  (D = %.4f)           %.2f" % (b, r, ev, d[ev], y*r))
    print("\nlaw, for each coupling: how far may beta rise until the step has halved, and does the size stay or fall?")
    lr = [math.log(r) for r in rs]
    for i, b in enumerate(beta):
        for j in range(i+1, len(beta)):
            if 2*rs[j] >= rs[i] and 2*EV[b] <= 34:
                v = D(2*EV[b], beta[j]); print("  box %2d at %.4f -> box %2d at %.4f : D %.4f -> %.4f %s" %
                      (EV[b], b, 2*EV[b], beta[j], D(EV[b], b), v, "" if v <= .01 else "LAW FAILS"))
    for i, b in enumerate(beta):
        tgt = lr[i]-math.log(2)
        for j in range(i, len(beta)-1):
            if lr[j] >= tgt >= lr[j+1]:
                f = (lr[j]-tgt)/(lr[j]-lr[j+1]); b2 = beta[j]+f*(beta[j+1]-beta[j]); x2 = X[beta[j]]+f*(X[beta[j+1]]-X[beta[j]])
                print("from %.4f the step has halved at about %.2f (reach %.2f); passing size %.2f -> %.2f : %s" %
                      (b, b2, b2-b, X[b], x2, "law holds" if x2 <= X[b] else "LAW FAILS"))
    # the Lean theorem good_box_of_refinement measures one refinement with the textbook step times exp(c/beta)
    def lnS(c, b): return 51/121*math.log(8*math.pi**2*b/33) - 4*math.pi**2*b/33 + c/b
    need = 0.0
    for i in range(len(beta)-1):
        true = lr[i]-lr[i+1]; two = lnS(0, beta[i])-lnS(0, beta[i+1]); need = max(need, (true-two)/(1/beta[i]-1/beta[i+1]))
    print("\nthe measured step falls faster than the bare textbook step here; a correction exp(c/beta) with c = %.0f covers all eight" % math.ceil(need))
    c = math.ceil(need)
    for b in (5.6924, 6.5, 10, 30, 100):
        lo, hi = b, b+2
        for _ in range(60):
            m = (lo+hi)/2; lo, hi = (m, hi) if lnS(c, b)-lnS(c, m) < math.log(2) else (lo, m)
        print("  one refinement (step halved) from beta = %-7g is a rise of %.3f" % (b, lo-b))
    a0, vox = 0.3999*0.448e-15, 3.5e-29
    print("halvings from the grid at 5.69 (%.2g m) to a grid of 3.5e-29 m: %.0f" % (a0, math.log2(a0/vox)))
