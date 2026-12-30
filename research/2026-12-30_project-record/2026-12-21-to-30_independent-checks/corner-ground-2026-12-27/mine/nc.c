// a plain body at every corner (positions = lit pattern + a sign), in the basis of the two sorts F (bit 1 = half unit, home after two turns). matrix-free
#include <complex.h>
#include <stdint.h>
typedef double complex Z;
void mv(int NC,int NS,const int*si,const int*sj,const int*ai,const int*aj,const int*bit,int nb,long no,const int32_t*occs,const int32_t*look,
        const uint32_t*lit /*[2^NC][nn] full lit config by parity vector*/, const int8_t*Lof /*unused*/, const int8_t*eps /*[NC][4][16]*/,
        const int*seamof /*[NC][4]*/, const double*aL,const double*bL /*[NC][16]: V = aL + bL * s*/, const Z*pm,const Z*ph /*[NS] amplitude i->j factor for step j->i? hermitian handled*/,
        double x,double t,double tp,const Z*v,Z*w){
  long nh=1L<<NC, nn=1L<<nb;
  #pragma omp parallel for schedule(dynamic,16)
  for(long o=0;o<no;o++){ int oc=occs[o]; long base=o*nn*nh; double d=x*__builtin_popcount(oc); int par=0; for(int c=0;c<NC;c++) par|=(__builtin_popcount((oc>>(4*c))&15)&1)<<c;
    for(long n=0;n<nn;n++){ uint32_t S=lit[(long)par*nn+n]; double dd=d; double off[16]; 
      for(int c=0;c<NC;c++){ int L=0; for(int a=0;a<4;a++) L|=((S>>seamof[c*4+a])&1)<<a; dd+=aL[c*16+L]; off[c]=bL[c*16+L]; }
      const Z*vv=v+base+n*nh; Z*ww=w+base+n*nh;
      for(long h=0;h<nh;h++){ Z z=dd*vv[h]; for(int c=0;c<NC;c++) z+=off[c]*vv[h^(1L<<c)]; ww[h]=z; } }
    for(int e=0;e<NS;e++){ int i=si[e],j=sj[e]; int oi=(oc>>(4*i))&15, oj=(oc>>(4*j))&15;
      for(int a=0;a<4;a++)for(int b=0;b<4;b++){
        int ni=oi^(1<<a), nj=oj^(1<<b); int addi=(ni>>a)&1, addj=(nj>>b)&1; Z amp=0; int ca=a<2, cb=b<2;
        // o' -> o.  o' has ni,nj
        if(ca==cb){ if(addi==addj) continue; if((a&1)!=(b&1)) continue; amp=ca?-t:-tp; /* addi: o' has the end at i, it steps i->j */ amp*= addi? ph[e]: conj(ph[e]); }
        else { if(addi!=addj) continue; int se=ca?(a&1):(b&1), sp=ca?(b&1):(a&1); Z m=pm[e*8+(ca?0:4)+se*2+sp]; amp= addi? conj(m): m; }
        if(amp==0) continue;
        int o2=(oc&~(15<<(4*i))&~(15<<(4*j)))|(ni<<(4*i))|(nj<<(4*j)); long k=look[o2]; if(k<0) continue;
        int sg=__builtin_popcount(oi&((1<<a)-1))+__builtin_popcount(oj&((1<<b)-1)); if(sg&1) amp=-amp;
        int par2=par^(1<<i)^(1<<j); long fl=bit[e]>=0?(1L<<bit[e]):0; long bi=1L<<i,bj=1L<<j;
        for(long n=0;n<nn;n++){ uint32_t S=lit[(long)par2*nn+(n^fl)]; int Li=0,Lj=0; for(int q=0;q<4;q++){ Li|=((S>>seamof[i*4+q])&1)<<q; Lj|=((S>>seamof[j*4+q])&1)<<q; }
          int ei=eps[(i*4+ai[e])*16+Li], ej=eps[(j*4+aj[e])*16+Lj]; const Z*vv=v+k*nn*nh+(n^fl)*nh; Z*ww=w+base+n*nh;
          for(long h=0;h<nh;h++){ int q=((h&bi)&&ei<0)^((h&bj)&&ej<0); if(q) ww[h]-=amp*vv[h]; else ww[h]+=amp*vv[h]; } }
      } } }
}
