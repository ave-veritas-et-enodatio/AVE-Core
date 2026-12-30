#!/usr/bin/env python3
"""The electron's row of waves at rest as a ladder of tanks coupled strongly and weakly in turn.
Own small check of numbers in the simulation thread's result (section 9ZD) and in the sixth
independent check. Put in: the two couplings 0.633 and 0.258 beats, the 174.1 GeV, 0.511 MeV.
A ladder is a table of numbers that stands still; nothing is stepped in time."""
import numpy as np
S,W=0.633,0.258
dB=lambda x:20*np.log10(abs(x))
def ladder(couplings):
    n=len(couplings)+1; H=np.zeros((n,n))
    for i,t in enumerate(couplings): H[i,i+1]=H[i+1,i]=t
    return H
def turns(first,n):          # n-1 couplings, starting with 'first'
    a,b=(W,S) if first=='w' else (S,W)
    return [a if i%2==0 else b for i in range(n-1)]
r=W/S
print(f"ratio strong/weak {S/W:.3f}; leak falls {-dB(r):.2f} dB for two waves, {-dB(r)/2:.2f} dB a wave")
print(f"110.65 dB by that rate: {110.65/(-dB(r)/2):.1f} waves")
print("\nWhole row, no cut")
for n in (14,26,27,28,30):
    e=np.linalg.eigvalsh(ladder(turns('s',n))); f=np.linalg.eigvalsh(ladder(turns('w',n)))
    a=np.sort(abs(e))[0]; b=np.sort(abs(f))
    # exact end-to-end leak by hand for even n (tiny numbers): W(1-r^2) r^(n/2-1)
    hand=W*(1-r*r)*r**(n/2-1) if n%2==0 else 0.0
    print(f"  {n} waves: ladder that starts strong, lowest level {a:.4f} beats; that starts weak, lowest {b[0]:.3e}, next {b[2]:.4f}"
          +(f"; by hand {hand:.3e} = {-dB(hand):.1f} dB under a beat" if hand else "; odd, one end tank only"))
print("\nCut in the middle and joined again (the weak force's label changes there)")
v,me=174.1e9,510998.95
for a in (13,14,15):
    # piece A: waves 1..a, piece B: waves 1..a mirrored; the joint J sits between the inner ends in both ladders alike
    out=[]
    for first in ('w','s'):
        c=turns(first,a)
        for J in (1e-3,1e-6):
            H=ladder(c+[J]+c[::-1]); ev=np.sort(abs(np.linalg.eigvalsh(H)))
            out.append((first,J,ev[:4]))
    print(f"  {a} + {a} waves")
    for f,J,ev in out:
        print(f"    ladder that starts {'weak ' if f=='w' else 'strong'}, joint {J:.0e} beats: lowest pairs {ev[0]/J:.3e}, {ev[2]/J:.3e} of the joint")
# by hand for an odd piece: electron = J (1-r^2) r^(a-1), partner = J (1-r^2)
a=15
print(f"\nBy hand, 15 + 15: electron {(1-r*r)*r**(a-1):.3e} of the joint = {-dB((1-r*r)*r**(a-1)):.1f} dB under it"
      f" -> {(1-r*r)*r**(a-1)*v/1e6:.3f} MeV; partner {(1-r*r):.3f} of the joint -> {(1-r*r)*v/1e9:.0f} GeV")
print(f"Joint counted as strong + weak: partner {S*(1-r*r)/(S+W):.2f} -> {S*(1-r*r)/(S+W)*v/1e9:.0f} GeV, electron {-dB(W*(1-r*r)*r**(a-1)/(S+W)):.1f} dB under it")
beat=1.054571817e-34*2.99792458e8/3.5e-29
print("\nBy hand, odd pieces and a joint of 174.1 GeV:")
for a in (11,13,15,17):
    print(f"  {a} + {a}: {(1-r*r)*r**(a-1)*v/1e6:.3f} MeV")
print("The two couplings are put in, so a match here is a setting and no proof.")
print(f"\nTwo ends of a row: 0.0524 beats = {0.0524*beat:.1f} J at 3.5e-29 m")
