#include "engine.h"
using U=unsigned long long;
U bit(int x){return 1ULL<<(x-1);}
int sz(U x){return __builtin_popcountll(x);}
int W;
vector<U>rules;
long long count5,nodes;
void branch(U chosen,U left,int start){
 ++nodes;
 int k=n-1-sz(chosen);
 if(sz(left)<k)return;
 if(k==0||sz(left)==k){
  if(k)chosen|=left;
  for(int i=start;i<(int)rules.size();i++)if(!(chosen&rules[i]))return;
  int j=0;
  for(U r=chosen;r;r&=r-1)v[j++]=1+__builtin_ctzll(r);
  v[j]=W;
  count5++;
  if(allbad()){
   cout<<"found ";for(int i=0;i<n;i++)cout<<v[i]<<" ";cout<<endl;exit(0);
  }
  return;
 }
 while(start<(int)rules.size() && (chosen&rules[start]))++start;
 U choices=left,mask=0;int budget=k,lim=0;
 for(int i=start;i<(int)rules.size();i++){
  if(chosen&rules[i])continue;
  U t=rules[i]&left;if(!t)return;
  if(!(mask&t)){mask|=t;if(--budget<0)return;}
  if(sz(t)<sz(choices))choices=t;
  if(sz(t)==1|| ++lim>300)break;
 }
 while(choices){
  U b=choices&-choices;choices^=b;left^=b;
  branch(chosen|b,left,start);
  if(sz(left)<k)break;
 }
}
int main(int argc,char**argv){
 for(n=atoi(argv[1]);n<=atoi(argv[2]);n++){
  N=n+1;count5=nodes=0;
  for(W=atoi(argv[3]);W<=atoi(argv[4]);W++){
   assert(W<=64);
   set<U> s;
   for(int b=2;b<=min(2*W,80);b++)for(int a=1;2*a<=b;a++)if(gcd(a,b)==1){
    U h=0;
    for(int x=1;x<W;x++){
     int r=min(a*x%b,b-a*x%b);
     if(n*r<b||N*W*r<(W+x)*b)h|=bit(x);
    }
    s.insert(h);
   }
   rules.assign(s.begin(),s.end());
   sort(rules.begin(),rules.end(),[](U a,U b){return sz(a)<sz(b)||(sz(a)==sz(b)&&a<b);});
   branch(0,bit(W)-1,0);
  }
  cout<<n<<" "<<nodes<<" "<<count5<<endl;
 }
}
