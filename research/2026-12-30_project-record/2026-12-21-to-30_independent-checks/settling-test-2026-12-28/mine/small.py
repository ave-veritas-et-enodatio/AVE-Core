import numpy as np
# pace of a squeezing wave in the settled foam, c^2 units: K/holds from the note's own se_books.txt
for n,K,h in [("fav 2.67",3.111,1.021),("fav 3",3.444,1.019),("fav 10",10.444,1.006),("fav 300",300.444,1.0),("vap .85",.489,1.85),("wave .85",.567,2.55),("vap 1",.556,2.),("wave 1",.667,3.),("vap 2",1.,3.),("wave 2",1.333,6.),("vap 5",2.333,6.),("wave 5",3.333,15.),("vap 7",3.222,8.),("wave 7",4.667,21.)]: print(n,'pace',round(np.sqrt(K/h),2))
# working assumption: price mu = e(1); pull left = measured level
N=3.683e6;s=1e-31;lev=5.25e-10
print('pull left over noise', lev*s**3/N, 'stretch of room needed, k=3', lev*s**3/N/3.444, 'film1 vapor', lev*s**3/N/.556)
