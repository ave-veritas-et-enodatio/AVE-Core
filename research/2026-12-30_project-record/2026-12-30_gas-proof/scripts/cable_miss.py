"""S3b, written after the independent check: how well does the lossless cable of cable_echo.py pass for a resistor, step by step?
The first text gave the average miss (rms). This gives the largest one from a given step on."""
import numpy as np, runpy, io, contextlib
with contextlib.redirect_stdout(io.StringIO()): runpy.run_path('cable_echo.py')
d = np.load('/tmp/cable.npz'); T, I = d['T'], d['I']; Z0 = 376.730313412
for a in (40, 60, 80, 100, 180, 300):
    m = (T > a) & (T < 760); x = I[m]*Z0 - 1
    print("from step %3d to 760: average miss (rms) %.1e, largest %.1e = one part in %.0f, at step %.0f. Mean ohms %.4f" % (a, np.sqrt(np.mean(x**2)), np.max(np.abs(x)), 1/np.max(np.abs(x)), T[m][np.argmax(np.abs(x))], Z0/(1 + np.mean(x))))
