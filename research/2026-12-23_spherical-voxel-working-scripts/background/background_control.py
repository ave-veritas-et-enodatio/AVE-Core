"""a control for the search: with contacts along x strong and weak by turns (1 +- 0.3) a gap is known to be there; does the same search keep and grow it from random angles"""
import sys
src = open(__file__.replace("control", "search")).read().split('if __name__ == "__main__":')[0]
sys.argv = ["x"] + sys.argv[1:5] + ["0", "1"]
exec(src)
mid = net2.B[net2.hS[use]][:, 0] + 0.5 * net2.hV[use][:, 0]; al = np.abs(net2.hV[use][:, 0]) > 0.5
for x in (0.1, 0.3):
    sg = sign[use] * np.where(al, np.where(np.round(mid - 0.5).astype(int) % 2 == 0, 1 + x, 1 - x), 1.0)
    print(x, "gap with no added angles", least(np.zeros(24)), "expected", 4 * x)
    for s in range(4):
        rng = np.random.default_rng(s); th0 = rng.uniform(-1, 1, 24); print("   start", round(least(th0), 5), "after the climb", round(least(climb(th0, rng)), 5))
