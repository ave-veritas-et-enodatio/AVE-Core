"""Added after the lines were run. The even push again with broader humps: does what is left between walls and seams shrink?"""
from lr_foam_added import *

if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex:
        jobs = {M: ex.submit(eased, M=M, n=(3, 3, 1)) for M in (4, 8, 12, 16)}; res = {M: j.result() for M, j in jobs.items()}
    save("foam_added2", {"hump %d voxel layers wide: largest miss over the top, walls and seams" % (2 * M): [r["walls less what is asked for at their place, largest"] / .1, r["seams less what is asked for at theirs, largest"] / .1] for M, r in res.items()})
