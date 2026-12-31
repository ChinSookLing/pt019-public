#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <set>
#include <tuple>
using namespace std;
using U=uint64_t;
U bad[9][64][33];
int n,N,u[7]; long long ct[3]; FILE *miss, *hits;
pair<int,int> pairs[21]; int np;
int bound(int d){
  U b[7]; int w[7][7]={},sum=0;
  for(int i=0;i<n;i++){b[i]=bad[N][d][u[i]];sum+=__builtin_popcountll(b[i]);}
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)
    w[i][j]=w[j][i]=__builtin_popcountll(b[i]&b[j]);
  int best[7]={}; for(int j=1;j<n;j++)best[j]=w[0][j];
  int t=0, mask=1;
  for(int k=1;k<n;k++){
    int j=-1;
    for(int i=1;i<n;i++)if(!(mask>>i&1)&&(j<0||best[i]>best[j]))j=i;
    mask|=1<<j; t+=best[j];
    for(int i=1;i<n;i++)best[i]=max(best[i],w[j][i]);
  }
  return d-1-sum+t;
}
bool safe(int a,int d){for(int i=0;i<n;i++){int r=a*u[i]%d;if(N*min(r,d-r)<d)return false;}return true;}
void printkey(FILE *f){fprintf(f,"N=%d u=",N);for(int i=0;i<n;i++)fprintf(f,"%s%d",i?",":"",u[i]);}
void one(){
  U seen=0;
  for(int k=0;k<np;k++){
    auto [i,j]=pairs[k];int d=u[i]+u[j];
    if((seen>>d)&1)continue;
    seen|=U(1)<<d;int L=bound(d);
    if(L>0){
      int a=1;while(a<d&&!safe(a,d))a++;if(a==d)abort();
      ct[k!=0]++;printkey(hits);fprintf(hits," pair=%d,%d d=%d a=%d L=%d\n",i+1,j+1,d,a,L);return;
    }
  }
  ct[2]++;printkey(miss);fputc('\n',miss);
}
void enumerate(int k,int lo){
  if(k==n){one();return;}
  for(int v=max(lo,k==n-1?25:1);v<=32-(n-1-k);v++){u[k]=v;enumerate(k+1,v+1);}
}
int main(int argc,char **argv){
  if(argc!=2)return 2;N=atoi(argv[1]);if(N<3||N>8)return 2;n=N-1;
  for(int d=3;d<64;d++)for(int v=1;v<=32;v++)for(int a=1;a<d;a++){
    int r=a*v%d;if(N*min(r,d-r)<d)bad[N][d][v]|=U(1)<<a;
  }
  char nm[40];snprintf(nm,sizeof(nm),"miss_N%d.txt",N);miss=fopen(nm,"w");
  snprintf(nm,sizeof(nm),"hits_N%d.txt",N);hits=fopen(nm,"w");if(!miss||!hits)return 3;
  pairs[np++]={0,n-1};for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(i||j!=n-1)pairs[np++]={i,j};
  enumerate(0,1);if(fclose(miss)||fclose(hits))return 4;
  printf("%d %lld %lld %lld %lld\n",N,ct[0],ct[1],ct[2],ct[0]+ct[1]+ct[2]);
}
