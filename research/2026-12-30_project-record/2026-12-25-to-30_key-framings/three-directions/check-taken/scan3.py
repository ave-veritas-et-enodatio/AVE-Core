from scan import *
kc=[round(0.05*i,2) for i in range(0,45)]
h=scan('eq_4_0.2_0.txt',0.2,0,kc,[21,22])
if not h: scan('eq_4_0.2_0.txt',0.2,0,[round(1.2+0.01*i,2) for i in range(0,51)],[21])
h=scan('eq_4_0.4_0.txt',0.4,0,kc,[21,22])
if not h: scan('eq_4_0.4_0.txt',0.4,0,[round(0.6+0.01*i,2) for i in range(0,41)],[21])
