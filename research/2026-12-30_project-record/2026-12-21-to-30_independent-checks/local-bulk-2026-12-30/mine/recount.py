# One job, one entry, put to every own rule of all three counts (first, R1, R2). (own, owed, off) before step 15 (razor check, Dec 29, rows after step 14)
top=dict(smooth=0,links_on=0,strings=1,readings=2,rows=4,flashes=3,ours=4)
first={'smooth':(0,0,0),'links_on':(2,1,1),'strings':(1,2,2),'readings':(3,5,0),'rows':(4,3,0),'flashes':(1,8,2),'ours':(8,1,0)}
R1={'smooth':(0,0,0),'links_on':(1,0,1),'strings':(0,2,3),'readings':(1,3,0),'rows':(2,3,0),'flashes':(0,6,2),'ours':(3,2,0)}
R2={'smooth':(0,0,0),'links_on':(1,0,1),'strings':(0,2,2),'readings':(1,6,0),'rows':(3,3,0),'flashes':(0,9,2),'ours':(4,3,0)}
C=lambda t,k:43+top[k]+t[k][0]+t[k][1]-t[k][2]
# what goes (-1) or comes back (+1): (count, kind, words, how: map = done by step 15, sure = both blind readers or the entry's own words say so, maybe = one reader or a toss-up)
E=[('first','rows',-1,'own 3 (equal top speeds) = c','map'),('R2','rows',-1,'own 3 (time stepped like one more row, so top speeds stay equal) = c','map'),
('first','readings',-1,'own 9 = m, told to each cell','map'),('first','flashes',-1,'own 6 (middle at zero) = j','map'),
('first','rows',-1,'own 2 (energy on the squares) gives a','sure'),('first','ours',-1,'own 2 (wall = capacitor) gives a','sure'),
('first','ours',-1,'own 12 (whole charge on a seam, a third on each voxel) = b (D1) or g (D2)','maybe'),
('R1','ours',-1,'own 9 (rules that let the walls carry Einstein\'s law) = m, as on readings','sure'),('R2','ours',-1,'own 9 (how size and pace of the voxels follow gravity\'s law) = m, as on readings','sure'),
('R2','ours',-1,'owed 3 (what keeps the top speeds equal) = c, as "by hand" on rows','sure'),
('R1','ours',-1,'own 2 (no wall pulls harder because of where it looks) = part of l','maybe'),('R2','ours',-1,'own 2, the same','maybe'),
('R2','ours',-1,'own 12 (where the other six color waves live) = o','maybe'),
('first','strings',+1,'i comes back: it follows from gravity\'s law on smooth space, too, and stays there','sure')]
T=dict(first=first,R1=R1,R2=R2)
for lvl,keep in (('before step 15',()),('step 15',('map',)),('evenly, sure ones',('map','sure')),('evenly, with toss-ups',('map','sure','maybe'))):
    print('%-22s'%lvl,end='')
    for k in top:
        v=[C(T[n],k)+sum(d for (nn,kk,d,w,h) in E if nn==n and kk==k and h in keep) for n in T]
        print(' %s %s'%(k,'/'.join(map(str,v))),end=' |')
    print()
