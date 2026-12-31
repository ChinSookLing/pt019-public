#include <stdio.h>
#include <stdlib.h>
/* Hesper TEST: S41 pair-denominator oracle. For N=3..8, 1<=u1<..<u_{N-1}<=U,
   search d=u_i+u_j (i<j), a=1..d-1 with N*min(r,d-r)>=d for r=a*u_k mod d, all k. */
static int U=24,N,n,u[16];static long cnt,hit,miss;static FILE*mf;
static int ok(int a,int d){for(int k=0;k<n;k++){int r=(int)((long)a*u[k]%d);int m=r<d-r?r:d-r;if((long)N*m<d)return 0;}return 1;}
static void test(void){cnt++;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int d=u[i]+u[j];for(int a=1;a<d;a++)if(ok(a,d)){hit++;return;}}
 /* n==1 single runner (N=2) not used */ miss++;fprintf(mf,"N=%d u=",N);for(int k=0;k<n;k++)fprintf(mf,"%d%c",u[k],k<n-1?',':'\n');}
static void rec(int pos,int lo){if(pos==n){test();return;}for(int v=lo;v<=U;v++){u[pos]=v;rec(pos+1,v+1);}}
int main(int c,char**v){if(c>1)U=atoi(v[1]);mf=fopen("miss.txt","w");long tc=0,th=0,tm=0;
 for(N=3;N<=8;N++){n=N-1;cnt=hit=miss=0;rec(0,1);printf("N=%d U=%d inputs=%ld witness=%ld miss=%ld\n",N,U,cnt,hit,miss);tc+=cnt;th+=hit;tm+=miss;}
 printf("TOTAL inputs=%ld witness=%ld miss=%ld\n",tc,th,tm);fclose(mf);return 0;}
