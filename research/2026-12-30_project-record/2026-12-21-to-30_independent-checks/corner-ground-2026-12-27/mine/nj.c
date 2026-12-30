// plain body at every corner, K kinds, any spin carriage. Basis: ends (4K bits a corner: e up,e dn,p up,p dn of each kind), lit pattern, sort label h (bit 1 = half unit).
// hs: the sort labels kept (nh of them); hpos: label -> place or -1. bg: standing ends of other kinds, parity a corner (bit)
#include <complex.h>
#include <stdint.h>
typedef double complex Z;
void mv(int NC,int K,int NS,const int*si,const int*sj,const int*ai,const int*aj,const int*bit,int nb,long no,const int64_t*occs,const int32_t*look,
        const uint32_t*lit,const int8_t*eps,const int*seamof,const double*aL,const double*bL,const double*ev /*[NS][16][16] strings between bodies, part that keeps sorts*/,const double*od /*part that turns both ends' sorts over*/,const double*gs /*[NS] strength of each seam*/,int strings,const double*wF /*[nh] added on the diagonal*/,const Z*pm,const Z*st /*[NS][2][2] b,a*/,
        int nh,const int*hs,const int*hpos,int bg,double x,double t,double tp,const Z*v,Z*w){
  long nn=1L<<nb; int B=4*K, M=(1<<B)-1;
  #pragma omp parallel for schedule(dynamic,16)
  for(long o=0;o<no;o++){ int64_t oc=occs[o]; long base=o*nn*nh; double d=x*__builtin_popcountll(oc); int par=0; for(int c=0;c<NC;c++) par|=(__builtin_popcount((oc>>(B*c))&M)&1)<<c; par^=bg;
    for(long n=0;n<nn;n++){ uint32_t S=lit[(long)par*nn+n]; double dd=d; double off[16]; int Lc[16];
      for(int c=0;c<NC;c++){ int L=0; for(int a=0;a<4;a++) L|=((S>>seamof[c*4+a])&1)<<a; dd+=aL[c*16+L]; off[c]=bL[c*16+L]; Lc[c]=L; }
      double oe[24]; if(strings) for(int e=0;e<NS;e++){ int z=e*256+Lc[si[e]]*16+Lc[sj[e]]; dd+=ev[z]; oe[e]=od[z]; }
      const Z*vv=v+base+n*nh; Z*ww=w+base+n*nh;
      for(int k=0;k<nh;k++){ Z z=(dd+wF[k])*vv[k]; if(nh>1) for(int c=0;c<NC;c++){ if(off[c]==0) continue; int q=hpos[hs[k]^(1<<c)]; if(q>=0) z+=off[c]*vv[q]; } if(strings) for(int e=0;e<NS;e++){ int q=hpos[hs[k]^(1<<si[e])^(1<<sj[e])]; if(q>=0) z+=oe[e]*vv[q]; } ww[k]=z; } }
    for(int e=0;e<NS;e++){ int i=si[e],j=sj[e]; int oi=(oc>>(B*i))&M, oj=(oc>>(B*j))&M;
      for(int kk=0;kk<K;kk++) for(int a=0;a<4;a++)for(int b=0;b<4;b++){ int A=4*kk+a, C=4*kk+b;
        int ni=oi^(1<<A), nj=oj^(1<<C); int addi=(ni>>A)&1, addj=(nj>>C)&1; Z amp=0; int ca=a<2, cb=b<2;
        if(ca==cb){ if(addi==addj) continue; Z u=st[e*4+(b&1)*2+(a&1)]; amp=(ca?-t:-tp)*(addi?u:conj(u)); }
        else { if(addi!=addj) continue; int se=ca?(a&1):(b&1), sp=ca?(b&1):(a&1); Z m=pm[e*8+(ca?0:4)+se*2+sp]; amp= addi? conj(m): m; }
        amp*=gs[e]; if(amp==0) continue;
        int64_t o2=(oc&~((int64_t)M<<(B*i))&~((int64_t)M<<(B*j)))|((int64_t)ni<<(B*i))|((int64_t)nj<<(B*j)); long k=-1,lo=0,hi=no-1; while(lo<=hi){ long md=(lo+hi)>>1; if(occs[md]==o2){k=md;break;} if(occs[md]<o2) lo=md+1; else hi=md-1; } if(k<0) continue;
        int sg=__builtin_popcount(oi&((1<<A)-1))+__builtin_popcount(oj&((1<<C)-1)); if(sg&1) amp=-amp;
        int par2=par^(1<<i)^(1<<j); long fl=bit[e]>=0?(1L<<bit[e]):0; int bi=1<<i,bj=1<<j;
        for(long n=0;n<nn;n++){ uint32_t S=lit[(long)par2*nn+(n^fl)]; int Li=0,Lj=0; for(int q=0;q<4;q++){ Li|=((S>>seamof[i*4+q])&1)<<q; Lj|=((S>>seamof[j*4+q])&1)<<q; }
          int ei=eps[(i*4+ai[e])*16+Li], ej=eps[(j*4+aj[e])*16+Lj]; const Z*vv=v+k*nn*nh+(n^fl)*nh; Z*ww=w+base+n*nh;
          for(int h=0;h<nh;h++){ int H=hs[h]; int q=((H&bi)&&ei<0)^((H&bj)&&ej<0); if(q) ww[h]-=amp*vv[h]; else ww[h]+=amp*vv[h]; } }
      } } }
}
