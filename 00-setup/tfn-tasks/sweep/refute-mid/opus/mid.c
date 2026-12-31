// REFUTE-MID：枚举 R 行（R=N−1 或 N）、速度 ≤B、互异、本原的表，门槛 θ=1/N；
// 要求每个 d≤N 都有倍数行、θ 安全集非空、安全点全在 N 阶相邻法里对 j/d<f/e 的开中间带
// (f/e−1/(Ne), j/d+1/(Nd)) 内；对这些表判 (Mid)：某相邻对中点 (2je+1)/(2de) 安全。全部整数精确。
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll; typedef __int128 i128;
typedef struct { ll p,q; } Q;
static int N,R,B; static int V[16];
static int cmpq(Q a,Q b){ i128 x=(i128)a.p*b.q, y=(i128)b.p*a.q; return x<y?-1:(x>y?1:0); }
static int safeq(Q t){ for(int i=0;i<R;i++){ ll r=(ll)((i128)V[i]*t.p % t.q); ll m=r<t.q-r?r:t.q-r; if((i128)N*m<t.q) return 0;} return 1; }
static ll gcdl(ll a,ll b){while(b){ll t=a%b;a=b;b=t;}return a;}
static Q mk(ll p,ll q){ ll g=gcdl(p<0?-p:p,q); return (Q){p/g,q/g}; }
// Farey 对
static int nf; static int Fj[4096],Fd[4096],Ff[4096],Fe[4096]; static Q FL[4096],FR[4096],Fmid[4096];
static void farey(void){ int a=0,b=1,c=1,d=N; nf=0;
  while(1){ if((ll)a*2>b) break; // a/b ≤1/2
    if((ll)c*2>(ll)d && (ll)a*2==(ll)b) break;
    Fj[nf]=a;Fd[nf]=b;Ff[nf]=c;Fe[nf]=d;
    FL[nf]=mk((ll)N*c-1,(ll)N*d);            // f/e − 1/(Ne)
    FR[nf]=mk((ll)N*a+1,(ll)N*b);            // j/d + 1/(Nd)
    Fmid[nf]=mk(2LL*a*d+1,2LL*b*d);
    nf++; if((ll)c*2>=d) break;
    int k=(N+b)/d; int na=c,nb=d,nc=k*c-a,nd=k*d-b; a=na;b=nb;c=nc;d=nd; }
}
static int which(Q t){ // t 所在法里区间下标：j/d ≤ t < f/e
  int lo=0,hi=nf-1; while(lo<hi){int m=(lo+hi+1)/2; if(cmpq((Q){Fj[m],Fd[m]},t)<=0) lo=m; else hi=m-1;} return lo; }
static Q bp[8192]; static int nb;
static int cmpbp(const void*a,const void*b){ return cmpq(*(Q*)a,*(Q*)b); }
static int inband(Q t,int strictL,int strictR){ int f=which(t); int a=cmpq(t,FL[f]), b=cmpq(t,FR[f]);
  return (strictL? a>0 : a>=0) && (strictR? b<0 : b<=0); }
static long long nlist=0,ncond=0,nfail=0,nfail2=0; static int maxprint=40,printed=0;
static FILE*out;
static void test(void){
  // 本原
  ll g=0; for(int i=0;i<R;i++) g=gcdl(g,V[i]); if(g!=1) return;
  nlist++;
  nb=0; bp[nb++]=(Q){0,1}; bp[nb++]=(Q){1,2};
  for(int i=0;i<R;i++){ int v=V[i]; for(int k=0;k<=v/2+1;k++) for(int s=-1;s<=1;s+=2){ ll p=(ll)N*k+s; if(p<0) continue; Q t=mk(p,(ll)N*v); if(cmpq(t,(Q){1,2})<=0) bp[nb++]=t; } }
  qsort(bp,nb,sizeof(Q),cmpbp); int u=0; for(int i=0;i<nb;i++) if(u==0||cmpq(bp[i],bp[u-1])) bp[u++]=bp[i]; nb=u;
  int any=0;
  for(int i=0;i<nb;i++){
    if(safeq(bp[i])){ any=1; if(!inband(bp[i],1,1)) return; }
    if(i+1<nb){ Q a=bp[i],b=bp[i+1]; Q m=mk(a.p*b.q+b.p*a.q,2*a.q*b.q);
      if(safeq(m)){ any=1; int f=which(m); if(cmpq(a,FL[f])<0||cmpq(b,FR[f])>0) return; } }
  }
  if(!any) return;
  ncond++;
  int midok=0, midok2=0;
  for(int f=0;f<nf;f++) if(safeq(Fmid[f])){ midok=1;
      int hasd=0,hase=0; for(int i=0;i<R;i++){ if(V[i]==Fd[f])hasd=1; if(V[i]==Fe[f])hase=1; }
      if(!hasd&&!hase) midok2=1; }
  if(!midok) nfail++;
  if(!midok2) nfail2++;
  fprintf(out,"%s%s",midok?"":"MIDFAIL ",(!midok2&&midok)?"MID2FAIL ":"");
  for(int i=0;i<R;i++) fprintf(out,"%d%c",V[i],i==R-1?'\n':' ');
}
static int cov[512]; static unsigned char *best; static int full;
static void dfs(int pos,int start,int mask){
  int rem=R-pos;
  if(rem==0){ if(mask==full) test(); return; }
  if(start>B) return;
  if(best[(size_t)start*(full+1)+(full&~mask)]>rem) return;
  for(int v=start;v<=B;v++){ V[pos]=v; dfs(pos+1,v+1,mask|cov[v]); }
}
int main(int c,char**argv){
  N=atoi(argv[1]); R=atoi(argv[2]); B=atoi(argv[3]); out=fopen(argv[4],"w");
  farey(); full=(1<<N)-1;
  for(int v=1;v<=B+1;v++){ cov[v]=0; if(v<=B) for(int d=1;d<=N;d++) if(v%d==0) cov[v]|=1<<(d-1); }
  best=malloc((size_t)(B+2)*(full+1));
  for(int m=0;m<=full;m++) best[(size_t)(B+1)*(full+1)+m]= m?99:0;
  for(int s=B;s>=1;s--) for(int m=0;m<=full;m++){ int a=best[(size_t)(s+1)*(full+1)+m], b=1+best[(size_t)(s+1)*(full+1)+(m&~cov[s])]; best[(size_t)s*(full+1)+m]= a<b?a:b; }
  dfs(0,1,0);
  fprintf(stderr,"N=%d R=%d B=%d 法里对=%d 本原且整除齐全=%lld 满足前提=%lld (Mid)失败=%lld (Mid,两端加倍)失败=%lld\n",N,R,B,nf,nlist,ncond,nfail,nfail2);
  fclose(out); return 0; }
