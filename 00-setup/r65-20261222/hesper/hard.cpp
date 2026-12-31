#include <cstdlib>
#include <cstdio>
#include <numeric>
int M; int v[7];
bool strong(){
  for(int i=0;i<7;i++){ long long D=7LL*v[i];
    for(int k=0;k<v[i];k++){ long long a=7*k+1; bool ok=true;
      for(int j=0;j<7&&ok;j++){ long long r=(a*v[j])%D; if(D-r<r) r=D-r; if(r<v[i]) ok=false;}
      if(ok) return true;}}
  return false;}
void rec(int d,int s){ if(d==7){int g=0;for(int i=0;i<7;i++)g=std::gcd(g,v[i]); if(g!=1)return;
   if(!strong()){for(int i=0;i<7;i++)printf("%d ",v[i]);printf("\n");} return;}
 for(int x=s;x<=M;x++){v[d]=x;rec(d+1,x+1);} }
int main(int c,char**a){M=atoi(a[1]);rec(0,1);}
