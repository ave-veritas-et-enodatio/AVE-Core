"""Does light's lag on a net of cubes go away if parts feel their neighbors?
Plain net: a capacitor on each wall, a coil round each seam, nobody feels anybody else.
Coupled net: each seam's loop feels the next loops beside it in its own plane, each wall feels the next wall along its own axis.
Units: a voxel is 1 wide, light's pace is 1. Free waves only. No quantum rule used."""
import numpy as np
rng=np.random.default_rng(3)
def beats(k,c,d):
    s=2*np.sin(k/2)                       # lattice steps along the three axes
    s2=s*s
    curl=1j*np.array([[0,-s[2],s[1]],[s[2],0,-s[0]],[-s[1],s[0],0]])
    D=np.diag(1+c*(s2.sum()-s2))          # loop facing axis i feels loops shifted along the two other axes
    T=np.diag(1+d*s2)                     # wall across axis i feels the next wall along i
    M=curl.conj().T@D@curl
    Ti=np.diag(1/np.sqrt(np.diag(T)))
    w2=np.sort(np.linalg.eigvalsh(Ti@M@Ti))
    return np.sqrt(np.maximum(w2,0))
def worst(n,c,d,dirs):
    out=[]
    for u in dirs:
        k=2*np.pi/n*u
        w=beats(k,c,d)[1:]
        out+=[1-x/(2*np.pi/n) for x in w]
    return min(out),max(out)
dirs=rng.normal(size=(2000,3)); dirs/=np.linalg.norm(dirs,axis=1)[:,None]
dirs=np.vstack([dirs,np.eye(3),np.ones(3)/3**.5,[2**-.5,2**-.5,0]])
print('lag of light in percent, least and most over 2,005 directions and both swings')
for n in (10,20,40,80):
    a=worst(n,0,0,dirs); b=worst(n,1/12,1/12,dirs); c=worst(n,-1/12,-1/12,dirs)
    print(f'{n:3d} voxels a wave: plain {100*a[0]:.4f} to {100*a[1]:.4f}, coupled by a twelfth {100*b[0]:.6f} to {100*b[1]:.6f}, by minus a twelfth {100*c[0]:.4f} to {100*c[1]:.4f}')
p=[worst(n,1/12,1/12,dirs)[1] for n in (20,40,80)]
print('power of the coupled lag:',round(np.log2(p[0]/p[1]),3),round(np.log2(p[1]/p[2]),3))
# the check's own run: only the coils of a row, K = 0.1, inductance divided by 1.2
for K in (0.1,-0.1):
    k=2*np.pi/20; w=2*np.sin(k/2)*np.sqrt((1+2*K)/(1+2*K*np.cos(k)))
    print(f'row of coils, K {K:+.1f}: lag {100*(1-w/k):.4f} percent; plain {100*(1-2*np.sin(k/2)/k):.4f}')
# what it does to the Crab's limit on the width, if the electron itself lagged by nothing
hbarc=1.054571817e-34*2.99792458e8; e=1.602176634e-19
kph=1.5e15*e/hbarc; slow=1/(2*(2.3e15/0.51099895e6)**2)
print(f'electron of 2.3 PeV slower than light by {slow:.3e}, light of 1.5 PeV has k = {kph:.3e} per meter')
a2=np.sqrt(slow*24)/kph
c4=[max(1-beats(0.05*u,1/12,1/12)[1:].min()/0.05 for u in dirs)/0.05**4][0]
a4=(slow/c4)**0.25/kph
print(f'width where light of 1.5 PeV lags as much as that electron: plain {a2:.2e} m, coupled {a4:.2e} m')
print(f'digits the coupling needs for the wider one: {2*np.log10(a4/a2):.1f}')
