from scan import *
kc=[round(1.70+0.01*i,2) for i in range(0,51)]
h=scan('fs_4_0_400_41.txt',0,0,kc,[41],pre=400)
if not h: h=scan('fs_4_0_400_41.txt',0,0,[1.8,1.85,1.9,1.95,2.0],[41],pre=400,ecs=(0.001,0.002,0.003,0.01,0.02,0.05))
cand=[1.9,1.95,1.35,0.75,0.3,0.25,0.35,0.4,0.0,1.0,0.5]
seeds=list(range(1,8))+[11,12,21,31,41]
scan('eq_4_0_0.txt',0,0,sorted({x[0] for x in h}|{1.9}),range(1,60))
scan('eq_4_0.2_0.txt',0.2,0,[1.35],range(1,60))
