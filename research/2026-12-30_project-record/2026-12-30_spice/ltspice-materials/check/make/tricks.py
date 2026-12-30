"""The metamaterial tricks: neat rows plus one device each"""
from cellnet import f
import numpy as np
def add(W,put,cube,LADDER,row10,flags,cell,diamond,CUBE,charged,BX):
    NOTE='* CELL is that of plain rows: this trick is not in it and shows on sheet M2 only'
    R='Neat rows plus one trick: '
    # t1 one way faster than the other: wall and seam tied through a gyrator
    put('t1-leaning','t1, leaning rows',[R+'waves run faster one way than the other. A gyrator ties every wall to its seam, as in a biased ferrite.','lean = 0.1 here so that it shows. In open space it has to be under a few parts in 10^14. Near a turning mass it is needed. One clock reads both ends of the row here: a lean that is the same everywhere and for everything is only a choice of clocks.'],flags(),'.param lean=0.1',cube(),
r'''.subckt LEANSTEP a b
* a ladder step whose charge also counts some of the seam's current, and whose flux also counts some of the wall's voltage
Ca a 0 {Cwall/2}
Cb b 0 {Cwall/2}
Vs a m 0
Ls m n {Lseam} Rser=1u Rpar=1e15
* di/dt of the seam: 1 H sees the copied current. dv/dt of the walls: 1 F sees the copied voltage
Fi 0 di Vs 1
Li di 0 1 Rser=1u Rpar=1e15
Ev dv 0 a 0 0.5
Ev2 dv2 dv b 0 0.5
Cv dv2 dv3 1
Vd dv3 0 0
Ga a 0 di 0 {lean*width/Cl*SLOW/2}
Gb b 0 di 0 {lean*width/Cl*SLOW/2}
Hn n b Vd {lean*width/Cl*SLOW}
.ends LEANSTEP''',row10(['X@i @a @b LEANSTEP']*10,'ten cubes that lean'),NOTE,charged())
    PUMP=r'''.subckt PUMPSTEP a b
* walls and seams that something changes all the time. A wall's charge is its capacitor now times its voltage now, put on 1 F: what flows into
* that 1 F is the wall's current. A seam's flux is kept in 1 F too. Half a wall on each side
.param fb={Cl/(20*width)/SLOW}
Bqa qa 0 V={Cwall/2}*(1+{swing_wall}*cos(2*TwoPi*{fb}*time+{turn}))*V(a)
Vqa qa ra 0
Cqa ra 0 1
Fa a 0 Vqa 1
Bqb qb 0 V={Cwall/2}*(1+{swing_wall}*cos(2*TwoPi*{fb}*time+{turn}))*V(b)
Vqb qb rb 0
Cqb rb 0 1
Fb b 0 Vqb 1
Gf 0 p a b 1
Cf p 0 1
Rf p 0 1e15
Bf a b I=V(p)/({Lseam}*(1+{swing_seam}*cos(2*TwoPi*{fb}*time+{turn})))
.ends PUMPSTEP'''
    for nm,sw,ss,t in(('t2-pumped-ohms','0.1','-0.1','the ohms swing at twice light\'s beat: it makes light, and the pump pays'),('t2-pumped-matched','0.1','0.1','pace swings, the ohms hold still: no wave grows, unless the pump runs along with light at nearly its pace. Growing space is such a line')):
        put(nm,'t2, pumped rows',[R+'something changes the line all the time. Here '+t+'.'],flags(),'.param swing_wall=%s        ; the wall\'s capacitor swings by this share\n.param swing_seam=%s        ; the seam\'s coil swings by this share\n.param turn=0'%(sw,ss),cube(),PUMP,row10(['X@i @a @b PUMPSTEP']*10,'ten pumped cubes'),NOTE)
    put('t3-powered','t3, powered rows',[R+'every other wall has a supply that feeds the wave, every other one a resistor that eats it, in balance.','Not passive. The supply pays 0.40 of a burst and the resistors burn it. Resistors and supplies make noise, and no sheet carries it. With it nature strikes this kind.'],flags(),'.param gain=0.02',cube(),
        row10([['X@i @a @b STEP','R@i @a 0 {%sZpart/gain}'%('' if i%2 else '-')] for i in range(10)],'ten cubes, supply and resistor by turns'),NOTE)
    X='Xlx wx 0 COIL lh={Lwall}\nXly wy 0 COIL lh={Lwall}\nXlz wz 0 COIL lh={Lwall}'
    LW='.param cut_cells=15           ; the coil across a wall stops every wave longer than this many voxels\n.param Lwall={Lseam*(cut_cells/TwoPi)**2}'
    put('t4-resonant','t4, resonant rows (also: a coil to ground at every place)',[R+'a coil across every wall. Below its beat a wall counts as a negative capacitor, and no wave passes.','That is a weight for light. Measured: under 1e-18 eV, so the real coil would have to be over 6e47 H. With the weight comes a third swing, push and pull, that stays in place.'],flags(),LW,cube(X=X),row10([['X@i @a @b STEP','Xla@i @a 0 COIL lh={2*Lwall}','Xlb@i @b 0 COIL lh={2*Lwall}'] for i in range(10)],'ten cubes with a coil across every wall'),charged(extra=lambda k,i,j,C:['Xl%d v%d v%d COIL lh={Lwall/%s}'%(k,i,j,f(C))] if k is not None else ['Xlfar @ 0 COIL lh={Lwall/%s}'%f(C)]))
    put('t5-nonlinear','t5, rows that bend',[R+'walls that hold more charge when the voltage is high. Strong light then slows itself, and makes three times its beat.','bend = 0.1 for each volt squared here so that it shows. That is less than measurements allow a voxel of 1e-31 m: light off light at the LHC leaves up to 2e5 for each volt squared (arXiv 1703.08450), and pairs alone do 6e21 in weak fields. What nobody can send is light of 1 V a voxel, 1e31 volts a meter.','Only the walls bend here. Pairs bend seams the other way, so lone light isn\'t slowed by them, only light that meets other light.'],flags(),'.param bend=0.1',cube(),
r'''.subckt BENDSTEP a b
* a wall whose charge is C v (1 + bend v^2), put on 1 F: what flows into that 1 F is the wall's current. Half a wall on each side
Bqa qa 0 V={Cwall/2}*V(a)*(1+{bend}*V(a)*V(a))
Vqa qa ra 0
Cqa ra 0 1
Fa a 0 Vqa 1
Bqb qb 0 V={Cwall/2}*V(b)*(1+{bend}*V(b)*V(b))
Vqb qb rb 0
Cqb rb 0 1
Fb b 0 Vqb 1
Ls a b {Lseam} Rser=1u Rpar=1e15
.ends BENDSTEP''',row10(['X@i @a @b BENDSTEP']*10,'ten cubes that bend'),NOTE)
    put('t6-hyperbolic','t6, hyperbolic rows (a wire medium)',[R+'a coil across the walls that face z only. Along the row one swing passes and the other comes back whole. On a slant both can pass, and there is a third wave.'],flags(),LW,cube(X='Xlz wz 0 COIL lh={Lwall}'),
        row10([['X@i @a @b STEP','Q@i @a @b'] for i in range(10)],'the y line of this row swings along z: a coil across each of its walls'))
    import re
    t=W['t6-hyperbolic']; t='\n'.join(l for l in t.split('\n') if not l.startswith('Qx'))
    t=re.sub(r'(?m)^Qy(\d) (\S+) (\S+)$',lambda m:'Xla%s %s 0 COIL lh={2*Lwall}\nXlb%s %s 0 COIL lh={2*Lwall}'%(m[1],m[2],m[1],m[3]),t); W['t6-hyperbolic']=t
    put('t7-handed','t7, handed rows',[R+'one ideal turn of the axes after every ten voxels, a pair of windings between the two sideways lines, the same at every beat. Sugar water is different, it turns light by the square of the beat.','hand = 0.01 of a radian a voxel here so that it shows. Over all of space 0.277 +- 0.057 degrees are measured, which is 3.7e-60 radian for each voxel if all turn alike. That is a reading and not a limit.'],flags(),'.param hand=0.01',cube(),
        '.subckt ROW10 x1 y1 x2 y2 params: from=0\n* ten cubes, then one turn for all ten: ideal windings between the two lines\n'+'\n'.join(LADDER.split('\n')[2:-1]).replace('x2','xt').replace('y2','yt')+'''
.param cc={cos(10*hand)} ss={sin(10*hand)}
Xc1 xt 0 x2 xh WIND n={cc}
Xc2 yt 0 xh 0 WIND n={-ss}
Xc3 xt 0 y2 yh WIND n={ss}
Xc4 yt 0 yh 0 WIND n={cc}
.ends ROW10''',NOTE,charged())
    d=[4/np.pi*(-1)**n/(2*n+1)**2 for n in range(4)]
    from numpy.linalg import solve
    m=np.arange(4); A=np.array([[(2*n+1.)**(2*r+1) for n in m] for r in m]); d=solve(A,np.array([1.,0,0,0]))
    S='\n'.join('.param s%s={%s}'%(q,'+'.join('(%s)*2*sin(%d*kk*u%s/2)'%(f(x),2*n+1,q) for n,x in enumerate(d))) for q in 'xyz')
    put('t8-long-links','t8, rows with long links',[R+'every seam also feels walls 1, 2 and 3 voxels further out, by windings with %s of the first one\'s ratio, by turns the other way round.'%', '.join('%.4g'%(x/d[0]) for x in d[1:]),'All parts are ordinary windings, coils and capacitors. The lag is gone up to the eighth power of voxel over wave. ONLY SHEETS M1 AND M3: the reach goes over more than one block.'],flags(),cube(S=S),'* no ROW10 here: these links reach over more than one block')
    prof=[1+0.2*np.exp(-0.5*((i-19.5)/6)**2) for i in range(40)]
    put('t9-graded','t9, graded rows',[R+'walls and seams both grow towards the middle of the row, by up to 20 percent, in step. That is how light runs past a mass: later, and with no echo.'],flags(),'.param tilt=0.2',cube(),
        '.subckt ROW10 x1 y1 x2 y2 params: from=0\n* ten cubes. from = 0, 10, 20 or 30: where in the row of forty this block sits\n'+'\n'.join('.param g%d={1+tilt*exp(-0.5*((from+%d-19.5)/6)**2)}'%(i,i) for i in range(10))+'\n'+'\n'.join('X%s%d %s %s STEP cc={g%d} ll={g%d}'%(q,i,q+'1' if i==0 else '%sm%d'%(q,i),q+'2' if i==9 else '%sm%d'%(q,i+1),i,i) for q in 'xy' for i in range(10))+'\n.ends ROW10',NOTE)
    net,_,_,C,L=diamond(); net['pos']=[np.zeros(3),np.array([.5,.5,.5])]
    put('t11b-four-ports','t11b, rows with four ports (diamond)',[R+'every part has four ports. A capacitor on each port, a coil round each ring of six. The leanest net: two waves and nothing else. The four big walls get 2.00 of a cube\'s farads where their shape gives 1.50, because twelve small walls are left out.','The three light electrons that this net carries at once are not in here.'],flags(),cell(net,'CELL','two parts with four ports, two phases (c and s)'),LADDER,charged('t11b'))
    put('t12-leaky','t12, rule-bound rows whose rule leaks',[R+'an interlock keeps what flows into a voxel equal to what flows out. If it holds, the circuit is that of plain rows. Here it leaks: a resistor across every wall.','leak = 0.01 for each voxel here so that it shows. The oldest light leaves each wall no less than 6e63 ohms (at most 1 part in 10,000 lost on its whole way).'],flags(),'.param leak=0.01',cube(X='Rlx wx 0 {Zpart/leak}\nRly wy 0 {Zpart/leak}\nRlz wz 0 {Zpart/leak}'),
        row10([['X@i @a @b STEP','R@i @a 0 {Zpart/leak}'] for i in range(10)],'ten cubes with a leak across every wall'),charged(extra=lambda k,i,j,C:['Rw%d v%d v%d {Zpart/leak/%s}'%(k,i,j,f(C))] if k is not None else ['Rfar @ 0 {Zpart/leak/%s}'%f(C)]))
    fib='LSLLSLSLLSLLSLSLLSLSLLSLLSLSLLSLLSLSLLSL'; g=(1+5**.5)/2; mean=(fib.count('L')*g+fib.count('S'))/len(fib)
    rows=['.subckt ROW10 x1 y1 x2 y2 params: from=0','* ten voxels of a row that never repeats: long and short by the golden ratio, each part by its own length','.param ll={%s} sh={%s}'%(f(g/mean),f(1/mean))]
    rows+=['* from picks the piece of the row: 0, 10, 20 or 30']+['.param w%d={%s}'%(i,'+'.join('%s*(1-min(1,abs(from-%d)))'%('ll' if fib[b+i]=='L' else 'sh',b) for b in(0,10,20,30))) for i in range(10)]
    rows+=['X%s%d %s %s STEP cc={w%d} ll={w%d}'%(q,i,q+'1' if i==0 else '%sm%d'%(q,i),q+'2' if i==9 else '%sm%d'%(q,i+1),i,i) for q in 'xy' for i in range(10)]+['.ends ROW10']
    l4=[(g if c=='L' else 1)/mean for c in fib[:4]]; side=sum(l4); ix=lambda a,b,c:(a%4)*16+(b%4)*4+c%4; wl=[]
    for a in range(4):
        for b_ in range(4):
            for c in range(4):
                p=(a,b_,c); s=[l4[x] for x in p]
                for d in range(3):
                    q=list(p); q[d]+=1; wl.append((ix(*p),ix(*q),s[(d+1)%3]*s[(d+2)%3]/((s[d]+l4[q[d]%4])/2)))
    put('t13-never-repeats','t13, rows that never repeat',[R+'long and short voxels in an order without repeats, like a quasicrystal. Each part by its own length.','NOT ON SHEET M1: a net without repeats has no single cell to close on itself.'],flags(),'* no CELL here: this row has no repeat','\n'.join(rows),charged(box=(64,wl,side,None),note='a piece of 4 x 4 x 4 voxels out of the same order, long and short in all three directions'))
