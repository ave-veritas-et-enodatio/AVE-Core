// half unit at each corner; matrix-free. NC corners, NS seams, seams with bit>=0 are stored, tree seams aren't.
#include <complex.h>
#include <stdint.h>
typedef double complex Z;
// occ: 4 bits a corner: eu ed pu pd. occs[] sorted list, look[] maps occ->index or -1
void mv(int NC,int NS,const int*si,const int*sj,const int*bit,int nb,long no,const int32_t*occs,const int32_t*look,
        const Z*U /*[NC][NS][2][2][2]: corner, seam, parity(0 even fwd,1 odd back)*/,const Z*pm /*[NS][2 way][2][2] e at i,p at j ; e at j,p at i*/,
        double x,double t,double tp,const Z*v,Z*w){
  long nh=1L<<NC, nn=1L<<nb;
  #pragma omp parallel for schedule(dynamic,16)
  for(long o=0;o<no;o++){ int oc=occs[o]; long base=o*nn*nh; double d=x*__builtin_popcount(oc);
    for(long q=0;q<nn*nh;q++) w[base+q]=d*v[base+q];
    for(int s=0;s<NS;s++){ int i=si[s],j=sj[s];
      int oi=(oc>>(4*i))&15, oj=(oc>>(4*j))&15;
      // all terms: remove/add one end at i, one at j. w[o] = sum_{o'} H[o,o'] v[o']
      for(int a=0;a<4;a++)for(int b=0;b<4;b++){
        int ni=oi^(1<<a), nj=oj^(1<<b); int addi=(ni>>a)&1, addj=(nj>>b)&1; // o' state
        Z amp=0; int ca=a<2, cb=b<2;
        if(ca==cb){ if(addi==addj) continue; if((a&1)!=(b&1)) continue; amp=ca?-t:-tp; }
        else { if(addi!=addj) continue; int se=ca?(a&1):(b&1), sp=ca?(b&1):(a&1); Z m=pm[s*8+(ca?0:4)+se*2+sp];
          // o has the pair (created from o') if addi==0 : amplitude m ; else o' has it: conj
          amp = addi? conj(m): m; }
        if(amp==0) continue;
        int o2=(oc&~(15<<(4*i))&~(15<<(4*j)))|(ni<<(4*i))|(nj<<(4*j)); long k=look[o2]; if(k<0) continue;
        int sg=__builtin_popcount(oi&((1<<a)-1))+__builtin_popcount(oj&((1<<b)-1)); if(sg&1) amp=-amp;
        // crossing goes from o' to o: parity at corner before = parity of o'
        int pi=__builtin_popcount(ni)&1, pj=__builtin_popcount(nj)&1;
        const Z*Ui=U+(i*NS+s)*8+pi*4, *Uj=U+(j*NS+s)*8+pj*4; long fl=bit[s]>=0?(1L<<bit[s]):0;
        Z M[4][4]; for(int r=0;r<4;r++)for(int c=0;c<4;c++) M[r][c]=amp*Ui[(r&1)*2+(c&1)]*Uj[(r>>1)*2+(c>>1)];
        long bi=1L<<i,bj=1L<<j;
        for(long n=0;n<nn;n++){ const Z*vv=v+k*nn*nh+(n^fl)*nh; Z*ww=w+base+n*nh;
          for(long h=0;h<nh;h++){ if(h&(bi|bj)) continue; Z in[4]={vv[h],vv[h|bi],vv[h|bj],vv[h|bi|bj]};
            for(int r=0;r<4;r++){ Z z=0; for(int c=0;c<4;c++) z+=M[r][c]*in[c]; ww[h|((r&1)?bi:0)|((r>>1)?bj:0)]+=z; } } }
      } } }
}
