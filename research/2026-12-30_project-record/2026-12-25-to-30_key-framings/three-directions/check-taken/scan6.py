from scan import *
kc=[round(0.05*i,2) for i in range(0,41)]
h=scan('eq_4_0.6_0.txt',0.6,0,kc,[21])
h=scan('eq_4_0.6_400.txt',0.6,0,kc,[21,22],pre=400)
h=scan('fs_5_0.2_0_42.txt',0.2,0,[1.3,1.35],[42],L=5)
h=scan('fs_6_0_400_41.txt',0,0,[1.9,1.92],[41],pre=400,L=6)
h=scan('hy_6_1.txt',0,1,[1.9],[61,62,71,72,81,82,5,7,31,3],pre=12000,env={'PREG':'0.1'},L=6)
