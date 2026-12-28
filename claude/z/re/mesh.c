// сетка с текстурой: треугольники, премноженная RGBA float, билинейно, 2x2 сглаживание
#include <math.h>
#include <string.h>
#define MIN(a,b) ((a)<(b)?(a):(b))
#define MAX(a,b) ((a)>(b)?(a):(b))
void tri(const float*T,int tw,int th,const float*P,const float*UV,const int*I,int n,float*B,int W,int H){
  for(int k=0;k<n;k++){const float*a=P+2*I[3*k],*b=P+2*I[3*k+1],*c=P+2*I[3*k+2],*ua=UV+2*I[3*k],*ub=UV+2*I[3*k+1],*uc=UV+2*I[3*k+2];
    float D=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]);if(fabsf(D)<1e-4f)continue;
    int x0=MAX(0,(int)floorf(MIN(a[0],MIN(b[0],c[0])))),x1=MIN(W-1,(int)ceilf(MAX(a[0],MAX(b[0],c[0])))),y0=MAX(0,(int)floorf(MIN(a[1],MIN(b[1],c[1])))),y1=MIN(H-1,(int)ceilf(MAX(a[1],MAX(b[1],c[1]))));
    for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float px=x+.5f,py=y+.5f;float v=((px-a[0])*(c[1]-a[1])-(c[0]-a[0])*(py-a[1]))/D,w=((b[0]-a[0])*(py-a[1])-(px-a[0])*(b[1]-a[1]))/D;
      if(v<-1e-5f||w<-1e-5f||v+w>1.00001f)continue;float u=1-v-w,s=u*ua[0]+v*ub[0]+w*uc[0]-.5f,t=u*ua[1]+v*ub[1]+w*uc[1]-.5f;
      int sx=(int)floorf(s),ty=(int)floorf(t);if(sx<0||ty<0||sx>=tw-1||ty>=th-1)continue;float fx=s-sx,fy=t-ty;const float*q=T+4*(ty*tw+sx),*r=q+4*tw;float o[4];
      for(int i=0;i<4;i++)o[i]=(q[i]*(1-fx)+q[4+i]*fx)*(1-fy)+(r[i]*(1-fx)+r[4+i]*fx)*fy;
      float*d=B+4*(y*W+x);if(o[3]>=d[3]||o[3]>.98f)memcpy(d,o,16);}}
}
void over(float*B,const float*S,long n){for(long i=0;i<n;i++){float a=1-S[4*i+3];if(a>=1.f)continue;for(int j=0;j<4;j++)B[4*i+j]=S[4*i+j]+B[4*i+j]*a;}}
