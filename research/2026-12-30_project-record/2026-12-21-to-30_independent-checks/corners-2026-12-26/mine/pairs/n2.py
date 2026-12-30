from neighbors import *
O = np.zeros(3); r = .7512
dirs = [(1, 0, 0), (1, 1, 0), (1, 1, 1), (3, 2, 1)]
def show(name, r, u, **p):
    P = 3 * r + 3 * u; e = sv(O, P, r, u, **p); H = 2 * np.pi * np.array((1., 0, 0))
    print("%-44s u %.4f price %.3f: at rest %s | speeds of the lowest pairs along 100 110 111 321: %s" % (name, u, P, np.round(e[:10:2], 4), [list(np.round(sv(.01 * np.array(d) / np.linalg.norm(d), P, r, u, **p)[:6:2] / .01 / light, 3)) for d in dirs]), flush=True)
for u in (0, .0446, .078, .2):
    show("p2 = p4 = 1/3", r, u, p2=1 / 3, p4=1 / 3)
    show("p1 = 2/3, p4 = 1/3 (the readers')", r, u, p1=2 / 3, p4=1 / 3)
    show("p1 = 1/3, p2 = 1/6, p4 = 1/3", r, u, p1=1 / 3, p2=1 / 6, p4=1 / 3)
    show("p2 = 1/3, p4 = .25, p5 = 1/6 ", r, u, p2=1 / 3, p4=.25, p5=1 / 6)
    show("p2 = 5/12, p4 = 1/12*..: p5 = .4", r, u, p2=(4 + .0) / 12 + 0, p4=(4 + .0) / 12, p5=0)
