#include <stdio.h>
#include <stdlib.h>
#include <string.h>
/* Hesper TEST: FSR v1.1 routing + S41 pair oracle on all 1<=u1<..<u_{N-1}<=U, N=3..8.
   k = k_sharp(N) = 5,4,4,4,4,5. fold/has_relation as tfn_sr.py v1.1 (pairs i<j, rows exclude j, dedup folded).
   handled: some pair has no relation -> FSR strict witness at that d checked (N*min > d).
   short: all pairs have relation -> S41 oracle closed witness (N*min >= d) over all pair d=u_i+u_j. */
static int U=24,N,n,u[16],K;static FILE*fo;
static long c_in,c_g1,c_hand,c_short,c_short_hit,c_short_strict,c_hand_fail,c_miss;
static int rel(int*rows,int m,int d){for(int i=0;i<m;i++)if(rows[i]==0)return 1;
 static unsigned char R[2][64];memset(R,0,sizeof R);R[0][0]=1; /* R[nz][res] */
 for(int i=0;i<m;i++){unsigned char T[2][64];memset(T,0,sizeof T);
  for(int z=0;z<2;z++)for(int r=0;r<d;r++)if(R[z][r])for(int t=-K;t<=K;t++){int rr=((r+t*rows[i])%d+d)%d;T[z||t!=0][rr]=1;}
  memcpy(R,T,sizeof R);}
 return R[1][0];}
static int wit(int d,int strict){for(int a=1;a<d;a++){int ok=1;for(int k=0;k<n&&ok;k++){int r=(int)((long)a*u[k]%d);int mm=r<d-r?r:d-r;if(strict?((long)N*mm<=d):((long)N*mm<d))ok=0;}if(ok)return a;}return 0;}
static void test(void){c_in++;int g=0;for(int k=0;k<n;k++){int a=g,b=u[k];while(b){int t=a%b;a=b;b=t;}g=a;}if(g==1)c_g1++;
 int hd=-1,ha=0;
 for(int i=0;i<n&&hd<0;i++)for(int j=i+1;j<n&&hd<0;j++){int d=u[i]+u[j],rows[16],m=0;
  for(int l=0;l<n;l++)if(l!=j){int x=u[l]%d;int f=x<d-x?x:d-x;int dup=0;for(int q=0;q<m;q++)if(rows[q]==f)dup=1;if(!dup)rows[m++]=f;}
  if(!rel(rows,m,d)){hd=d;ha=wit(d,1);}}
 if(hd>0){c_hand++;if(!ha)c_hand_fail++;fprintf(fo,"N=%d u=",N);for(int k=0;k<n;k++)fprintf(fo,"%d%s",u[k],k<n-1?",":"");fprintf(fo," gcd=%d route=FSR d=%d a=%d strict=%d\n",g,hd,ha,ha>0);return;}
 c_short++;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int d=u[i]+u[j];int a=wit(d,0);if(a){c_short_hit++;int s=wit(d,1);if(s)c_short_strict++;
   fprintf(fo,"N=%d u=",N);for(int k=0;k<n;k++)fprintf(fo,"%d%s",u[k],k<n-1?",":"");fprintf(fo," gcd=%d route=SHORT oracle d=%d a=%d\n",g,d,a);return;}}
 c_miss++;fprintf(fo,"N=%d u=... MISS\n",N);}
static void rec(int pos,int lo){if(pos==n){test();return;}for(int v=lo;v<=U;v++){u[pos]=v;rec(pos+1,v+1);}}
int main(int c,char**v){if(c>1)U=atoi(v[1]);int ks[9]={0,0,0,5,4,4,4,4,5};char fn[64];sprintf(fn,"records_U%d.txt",U);fo=fopen(fn,"w");
 long T[8]={0};
 for(N=3;N<=8;N++){n=N-1;K=ks[N];c_in=c_g1=c_hand=c_short=c_short_hit=c_short_strict=c_hand_fail=c_miss=0;rec(0,1);
  printf("N=%d k=%d U=%d inputs=%ld gcd1=%ld FSR_handled=%ld (strict_fail %ld) short=%ld short_oracle_hit=%ld (first-hit d also strict %ld) miss=%ld\n",N,K,U,c_in,c_g1,c_hand,c_hand_fail,c_short,c_short_hit,c_short_strict,c_miss);
  T[0]+=c_in;T[1]+=c_hand;T[2]+=c_short;T[3]+=c_short_hit;T[4]+=c_miss;T[5]+=c_hand_fail;T[6]+=c_g1;}
 printf("TOTAL inputs=%ld gcd1=%ld FSR_handled=%ld strict_fail=%ld short=%ld short_hit=%ld miss=%ld\n",T[0],T[6],T[1],T[5],T[2],T[3],T[4]);fclose(fo);return 0;}
