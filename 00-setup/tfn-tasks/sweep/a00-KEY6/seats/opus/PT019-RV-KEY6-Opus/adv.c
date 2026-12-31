#include <stdio.h>
#include <stdlib.h>
typedef long long L; int N,H,R; L V[16];
L gcdl(L a,L b){while(b){L t=a%b;a=b;b=t;}return a;}
int okt(L a,L d){for(int i=0;i<R;i++){L r=(a%d)*(V[i]%d)%d,m=r<d-r?r:d-r;if((L)N*m<d)return 0;}return 1;}
int has(){for(int i=0;i<R;i++){L w=V[i];for(L k=0;k<w;k++){L a=N*k+1,d=N*w;if(2*a>d)break;if(okt(a,d))return 1;}}return 0;}
int c[16]; L cnt[8]={0};
/* A：定向 b */
void A(int g){ L l3=1; for(L q=H+1;q<=H+3;q++) l3=l3/gcdl(l3,q)*q;
  for(int s=1;s<=6*H+3;s++){ L bs[2000];int nb=0;
    for(L k=1;k<=300&&l3*k<=1000000;k++) bs[nb++]=l3*k;
    for(L k=1;k<=300;k++) bs[nb++]=(L)s*k;
    for(L p=H+1;p<=H+3;p++)for(L q=p+1;q<=H+3;q++){L l=p/gcdl(p,q)*q;for(L k=1;k<=100;k++)bs[nb++]=l*k;}
    L hc[]={720720,360360,55440,27720,5040,2520,1000000,999999,524288,531441};for(int i=0;i<10;i++)bs[nb++]=hc[i];
    for(int i=0;i<nb;i++){for(int j=0;j<H;j++)V[j]=(L)g*c[j];V[H]=s;V[H+1]=bs[i];cnt[0]++;
      if(!has()){cnt[1]++;printf("FAIL-A N=%d g=%d s=%d b=%lld core",N,g,s,bs[i]);for(int j=0;j<H;j++)printf(" %d",c[j]);printf("\n");}}}}
/* B：§4.3 第 2 步：x=(C,1,1) 的首个端点解；对 s,b 与 g 互素，检查 (x+j)/g 是否有一个 j 使 (gC,s,b) 过 D3 */
void B(int g,int S){ for(int j=0;j<H;j++)V[j]=c[j];V[H]=1;V[H+1]=1; L xa=-1,xd=0;
  for(int i=0;i<R&&xa<0;i++){L w=V[i];for(L k=0;k<w;k++){L a=N*k+1,d=N*w;if(2*a>d)break;if(okt(a,d)){xa=a;xd=d;break;}}}
  for(int s=1;s<=S;s++)if(gcdl(s,g)==1)for(int b=s;b<=S;b++)if(gcdl(b,g)==1){
    for(int j=0;j<H;j++)V[j]=(L)g*c[j];V[H]=s;V[H+1]=b;cnt[2]++;int okj=0;
    for(L j=0;j<g&&!okj;j++) if(okt(xa+j*xd,g*xd)) okj=1;
    if(!okj){cnt[3]++; if(cnt[3]<10){printf("B 无共同 j：N=%d g=%d s=%d b=%d x=%lld/%lld core",N,g,s,b,xa,xd);for(int j=0;j<H;j++)printf(" %d",c[j]);printf(" 全表有解=%d\n",has());}}}}
/* C：§4.4，N≥8，核心 2C，s,b 皆奇；q 取不整除 C 的最小奇数 5≤q≤N；三点之一过 */
void Cc(int S){ int q=0; for(int qq=5;qq<=N;qq+=2){int dv=0;for(int j=0;j<H;j++)if(c[j]%qq==0)dv=1;if(!dv){q=qq;break;}} if(!q)return;
  for(int s=1;s<=S;s+=2)for(int b=s;b<=S;b+=2){for(int j=0;j<H;j++)V[j]=2L*c[j];V[H]=s;V[H+1]=b;cnt[4]++;
    if(!(okt(1,2*q)||okt(q+2,2*q)||okt(1,q))){cnt[5]++;if(cnt[5]<10)printf("C 三点全败 N=%d q=%d s=%d b=%d\n",N,q,s,b);}}}
void ms(int i,int lo,int mode){if(i==H){
  if(mode==0) for(int g=1;g<=24;g++) A(g);
  if(mode==1){ int G0=(N==5)?9:(N<8?5:3), G1=(N==5)?16:(N<8?8:6); for(int g=G0;g<=G1;g++) B(g,N==5?200:80);} 
  if(mode==2) Cc(N<=10?201:101);
  return;} for(int v=lo;v<=H;v++){c[i]=v;ms(i+1,v,mode);}}
int main(int a,char**g){int mode=atoi(g[1]);for(N=atoi(g[2]);N<=atoi(g[3]);N++){H=N-3;R=N-1;ms(0,1,mode);}
 if(mode==0)printf("A 定向 b（l3 倍数、s·k、双整除倍数、大合数；g≤24，s≤6H+3），N=%s..%s：表 %lld，无解 %lld\n",g[2],g[3],cnt[0],cnt[1]);
 if(mode==1)printf("B §4.3 第 2 步（N=5:g=9..16；N=6,7:g=5..8；N=8,9:g=3..6）N=%s..%s：表 %lld，无共同 j %lld\n",g[2],g[3],cnt[2],cnt[3]);
 if(mode==2)printf("C §4.4 三点（2C、s,b 奇），N=%s..%s：表 %lld，三点全败 %lld\n",g[2],g[3],cnt[4],cnt[5]);}
