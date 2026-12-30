/* Every one of the 2^n sets of numbers, one after the other. Walk down a tree: take number i or leave it.
   When it's taken, its row is swept out of all other rows. A number whose row is then empty follows from the set. */
#include <math.h>
#include <string.h>
#include <stdlib.h>
#include <omp.h>
#define N 26
#define MM 64
typedef struct { double a[N][MM]; } T;
typedef struct { long long more, most, by[N+1]; } R;
static int n, m;
static inline int empty(const double *r){ double x=0; for(int j=0;j<m;j++){ double y=fabs(r[j]); if(y>x) x=y; } return x<1e-7; }
static void take(const T *s, T *d, int i){
  int p=0; double best=0; for(int j=0;j<m;j++){ double y=fabs(s->a[i][j]); if(y>best){best=y;p=j;} }
  if(best<1e-7){ memcpy(d,s,sizeof(double)*MM*n); return; }
  for(int k=0;k<n;k++){ double f=s->a[k][p]/s->a[i][p]; if(f==0){ memcpy(d->a[k],s->a[k],sizeof(double)*m); continue; }
    for(int j=0;j<m;j++) d->a[k][j]=s->a[k][j]-f*s->a[i][j]; }
}
static void walk(const T *s, int i, unsigned S, int size, R *r){
  if(i==n){ int c=0; for(int k=0;k<n;k++) if(!(S>>k&1u) && empty(s->a[k])) c++; if(c){ r->more++; r->by[size]++; if(c>r->most) r->most=c; } return; }
  walk(s,i+1,S,size,r); T d; take(s,&d,i); walk(&d,i+1,S|1u<<i,size+1,r);
}
void sweep(const double *A, int n_, int m_, long long *out, double *sec){
  n=n_; m=m_; double t0=omp_get_wtime(); int top=n<8?n:8; R tot; memset(&tot,0,sizeof tot);
  #pragma omp parallel
  { R r; memset(&r,0,sizeof r);
    #pragma omp for schedule(dynamic,1)
    for(int q=0;q<(1<<top);q++){ T a,b; T *s=&a,*d=&b; for(int k=0;k<n;k++) memcpy(s->a[k],A+k*m,sizeof(double)*m); int size=0;
      for(int i=0;i<top;i++) if(q>>i&1){ take(s,d,i); T*x=s; s=d; d=x; size++; }
      walk(s,top,(unsigned)q,size,&r); }
    #pragma omp critical
    { tot.more+=r.more; if(r.most>tot.most) tot.most=r.most; for(int k=0;k<=n;k++) tot.by[k]+=r.by[k]; } }
  out[0]=tot.more; out[1]=tot.most; for(int k=0;k<=n;k++) out[2+k]=tot.by[k]; *sec=omp_get_wtime()-t0;
}
