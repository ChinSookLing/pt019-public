#include<bits/stdc++.h>
using namespace std;
using ll=long long;
int n,N,m; long long narrow=0; bool go; int v[64];
bool test(int j){
int w=v[j];ll p=-1,q=1,s=1,t=1;bool ok=false;
for(int i=0;i<n;i++)if(i!=j){
 int b=n*v[i];for(int a=1;a*2<=b;a+=n){
  int l=0,d=1,r=N,e=1;bool bad=false;
  for(int k=0;k<n;k++)if(k!=j){
   int x=v[k];int z=a*x%b;if(min(z,b-z)<v[i]){bad=true;break;}
   int g=a*x/b,L=N*g+1,R=N*g+N-1;
   if(L*d>l*x)l=L,d=x;
   if(R*e<r*x)r=R,e=x;
  }
  if(bad)continue;
  ll x=r*d-l*e,y=d*e;
  if(x*q>y*p||(x*q==y*p&&l*t<s*d)){
   s=l;t=d;ok=false;
   p=x;q=y;if(x*w>=2*y)return true;
   int h=(2*l*w+N*d)/(2*N*d);
   if(!((N*h-1)*d<l*w&&r*w<(N*h+1)*e))ok=true;
  }
 }
}
return ok;
}

bool allbad(){
 for(int j=n-1;j>=0;j--)if(test(j))return false;
 return true;
}
