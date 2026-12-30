"""Does "alike in all three directions" bring the half turn?  2026-12-30.
Counter-case, tried: a line with three amounts a hand and a weight, that is light's own line (curl) with a tie between its two hands.
Paper sum, distributed, lossless, small signal, beats in units of the rest beat's own scale. Known math, nothing fitted.
Energy: the tables are Hermitian, so what a wave holds it keeps: in = stored, out = nothing.
Finding: both lines look alike from every direction. Two amounts a hand turn by halves, three by whole turns.
What tells them apart: with three amounts the lengthwise part stays at the rest beat at every wavelength, it never runs.
So the half turn comes from asking that EVERY amount on the line runs (beat^2 = rest^2 + push^2 for all of them), or from taking the smallest line."""
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(1); eps=np.zeros((3,3,3))
for a,b,c,s in((0,1,2,1),(1,2,0,1),(2,0,1,1),(0,2,1,-1),(2,1,0,-1),(1,0,2,-1)): eps[a,b,c]=s
three=[-1j*eps[k] for k in range(3)]                                                      # curl: light's own line
two=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
def H(J,p,m): n=len(J[0]); a=sum(x*q for x,q in zip(J,p)); return np.block([[a,m*np.eye(n)],[m*np.eye(n),-a]])
for name,J,g in(('two amounts a hand  ',two,.5),('three amounts a hand',three,1.)):
    worst=0
    for _ in range(300):
        p=rng.normal(size=3)*2; q=np.linalg.norm(p)*np.array([0,0,1.]); worst=max(worst,abs(np.linalg.eigvalsh(H(J,p,.7))-np.linalg.eigvalsh(H(J,q,.7))).max())
    w=np.linalg.eigvalsh(H(J,[0,0,1.3],.7)); U=expm(-2j*np.pi*g*J[2])
    print(name,'| directions differ by at most %.0e | beats at rest 0.7 and push 1.3: %s, triangle %.4f | one whole turn: times %+.0f'%(worst,np.round(w[w>0],4),np.hypot(.7,1.3),U[0,0].real))
