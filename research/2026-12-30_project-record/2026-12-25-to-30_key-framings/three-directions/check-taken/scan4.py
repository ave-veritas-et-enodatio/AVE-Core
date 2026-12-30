from scan import *
kc=[0.0,1.35,1.5,1.9,1.92,2.0]
h=scan('nb_4_1_0.txt',0,1,kc,list(range(1,45)))
h=scan('nb_4_0.1_0.txt',0,0.1,kc,list(range(1,45)))
h=scan('np_4_0.3_2_a.txt',0,0.3,kc,list(range(1,60)),env={'NONECK':'2'})
h=scan('np_4_0_2_a.txt',0,0,kc,list(range(1,60)),env={'NONECK':'2'})
