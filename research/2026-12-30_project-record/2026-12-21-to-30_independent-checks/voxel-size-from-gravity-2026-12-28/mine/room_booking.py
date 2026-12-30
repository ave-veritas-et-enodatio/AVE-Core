"""my own: the springy wall's middle term booked on the walls (area x span) or on the room. In flat space area x span adds up to three rooms a voxel, so section 9LB can't tell."""
import json, numpy as np
D='/home/user/audit47/full/research/2026-12-23_spherical-voxel-working-scripts/gravitysize/out/'
N=11.6494; A1=2.65737; X=lambda k: 7.0898*np.sqrt(k)
for K in (10,60,200):
    d=json.load(open(D+f'even_{K}.json')); F=d['fits']; q=['walls','walls x span','walls x span^2']
    m=[F[i]['flat'] for i in q]; s=[F[i]['slope'] for i in q]; e0=F['noise, whole lines']['flat']; kn=-F['noise, whole lines']['slope']
    for st in (6.25,10,19):
        c2=st*N/(2*A1)
        c0,c1=np.linalg.solve([[m[0],m[1]],[2*m[0],3*m[1]]],[-e0-c2*m[2],e0-4*c2*m[2]])
        own=-(c0*s[0]+c1*s[1]+c2*s[2])
        line=f'evened {K:3d} stiff {st:5}: c0 {c0:7.2f} c1 {c1:7.2f} c2 {c2:6.2f}; own {own:+.3f} -> {X(kn+own):.2f}'
        if c0>0:
            l0=(c0/c2)**.5; b=-2*c2*l0; k=-(c0*s[0]+b*s[1]+c2*s[2]); line+=f'; bare spring l0 {l0:.2f}, {3*(c1-b):+.1f} beats a room; share {k:+.3f} -> {X(kn+k):.2f}'
        else: line+='; c0 under nought, no bare spring'
        line+=f'; whole middle term on the room {-(c0*s[0]+c2*s[2]):+.3f}'
        print(line)
