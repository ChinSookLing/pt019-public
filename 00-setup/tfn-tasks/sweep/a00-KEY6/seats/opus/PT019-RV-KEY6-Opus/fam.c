/* 主定理反驳：N 人，核心 g·c_i（c_i∈[1,H] 可重复多重集，H=N−3），外加 s,b（1..S，允许 s=b、等于核心行）。
   对每张表在完整端点族 t=(Nk+1)/(Nw)（w 为任一行、0≤k<w）上做 D3；无解则打印（真反例候选）。 */
#include <stdio.h>
#include <stdlib.h>
typedef long long L;
int N,H,R,V[16]; L tot=0,fail=0;
int ok(L a,L d){for(int i=0;i<R;i++){L r=(a*V[i])%d,m=r<d-r?r:d-r;if((L)N*m<d)return 0;}return 1;}
int has(){for(int i=0;i<R;i++){L w=V[i];for(L k=0;k<w;k++){L a=N*k+1,d=N*w;if(2*a>d)break;if(ok(a,d))return 1;}}return 0;}
int c[16];
void run(int G,int S){for(int g=1;g<=G;g++)for(int s=1;s<=S;s++)for(int b=s;b<=S;b++){
  for(int i=0;i<H;i++)V[i]=g*c[i];V[H]=s;V[H+1]=b;tot++;
  if(!has()){fail++;if(fail<20){printf("FAIL N=%d:",N);for(int i=0;i<R;i++)printf(" %d",V[i]);printf("\n");}}}}
void ms(int i,int lo,int G,int S){if(i==H){run(G,S);return;}for(int v=lo;v<=H;v++){c[i]=v;ms(i+1,v,G,S);}}
int main(int a,char**g){N=atoi(g[1]);H=N-3;R=N-1;int G=atoi(g[2]),S=atoi(g[3]);ms(0,1,G,S);
 printf("N=%d g≤%d s≤b≤%d：核心多重集×g×(s,b) 表 %lld，无解 %lld\n",N,G,S,tot,fail);}
