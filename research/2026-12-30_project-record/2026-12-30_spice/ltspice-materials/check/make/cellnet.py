"""Writes a net (walls, seams) as a SPICE block: one repeat of the net, closed on itself with a twist, so that it is an endless net seen by one wave."""
import numpy as np
f=lambda x:('%.9g'%x)
def centers(net):
    """where each wall sits: halfway along its step. Needs the place of each voxel in the repeat"""
    pos=net.get('pos',[np.zeros(3)]*net['n']); return [np.array(pos[i])+np.array(v)/2 for i,j,R,v,C in net['links']]
def cell(net,name,comment):
    """pins side1 side2 push. Settings from outside: cells (widths in one wave), nx ny nz (where it runs), px py pz (which way side1 swings), Cwall, Lseam (of a cube)"""
    A=net['A']; mid=centers(net); vol=net['vol']; o=['.subckt %s side1 side2 push'%name,'* '+comment,
      '.param nn={sqrt(nx**2+ny**2+nz**2)} pp={sqrt(px**2+py**2+pz**2)}','.param ux={nx/nn} uy={ny/nn} uz={nz/nn} ax={px/pp} ay={py/pp} az={pz/pp}',
      '.param bx={uy*az-uz*ay} by={uz*ax-ux*az} bz={ux*ay-uy*ax} kk={TwoPi/cells}']
    for l,(i,j,R,v,C) in enumerate(net['links']):
        for q in 'cs': o+=['Cw%d%s w%d%s 0 {%s*Cwall}'%(l,q,l,q,f(C)),'Rw%d%s w%d%s 0 {Zpart*1e8}'%(l,q,l,q)]
    for p,(L,ls) in enumerate(net['loops']):
        c=sum(mid[l]+np.array(R)@A for l,s,R in ls)/len(ls); 
        for t,(l,s,R) in enumerate(ls):
            d=mid[l]+np.array(R)@A-c; o.append('.param g%d_%d={kk*(%s*ux+(%s)*uy+(%s)*uz)}'%(p,t,f(d[0]),f(d[1]),f(d[2])))
        for q in 'cs':
            n='s%d%s'%(p,q); o+=['V%s 0 %s_a 0'%(n,n),'L%s %s_a %s_b {%s*Lseam} Rser=1u Rpar=1e15'%(n,n,n,f(L)),'R%s %s_b %s_0 {Zpart*1e-8}'%(n,n,n)]
            m=2*len(ls); 
            for t,(l,s,R) in enumerate(ls):
                g='g%d_%d'%(p,t)
                for h,(qq,e) in enumerate((('c','cos(%s)'%g if q=='c' else 'sin(%s)'%g),('s','-sin(%s)'%g if q=='c' else 'cos(%s)'%g))):
                    a='%s_%d'%(n,2*t+h); b='%s_%d'%(n,2*t+h+1) if 2*t+h+1<m else '0'; r='{%s(%s)}'%('' if s>0 else '-',e)
                    o+=['E%s_%d %s %s w%d%s 0 %s'%(n,2*t+h,a,b,l,qq,r),'F%s_%d 0 w%d%s V%s %s'%(n,2*t+h,l,qq,n,r)]
    # the three handles: ideal windings that push every wall with an even field
    for pin,(a,b,c) in(('side1',('ax','ay','az')),('side2',('bx','by','bz')),('push',('ux','uy','uz'))):
        o.append('V%s %s %s_0 0'%(pin,pin,pin)); m=len(net['links'])
        for l,(i,j,R,v,C) in enumerate(net['links']):
            r='{%s*(%s*%s+(%s)*%s+(%s)*%s)}'%(f(C/vol),f(v[0]),a,f(v[1]),b,f(v[2]),c); y='%s_%d'%(pin,l+1) if l<m-1 else '0'
            o+=['E%s_%d %s_%d %s w%dc 0 %s'%(pin,l,pin,l,y,l,r),'F%s_%d 0 w%dc V%s %s'%(pin,l,l,pin,r)]
    o.append('.ends %s'%name); return '\n'.join(o)
