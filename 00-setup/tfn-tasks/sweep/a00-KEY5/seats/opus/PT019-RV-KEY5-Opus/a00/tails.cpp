// C++17. Integer-only checks for the finite branches and the two tail cutoffs.
#include <iostream>
#include <vector>
#include <numeric>
#include <algorithm>
#include <cstdlib>
#include <cassert>
using namespace std;
using ll=long long; using wide=__int128_t;
struct rat{ll a,d;bool operator<(rat r)const{return (wide)a*r.d<(wide)d*r.a;}};
struct seg{rat l,r; int b; bool operator<(seg j)const{return r<j.r;}};
int cap(vector<seg> &L){
 rat last={-1,1};int a=0;
 for(auto e:L)if(last<e.l){a++;last=e.r;}
 return a;
}
const int MX=20;int m,n,V[MX];
int demand(int i){
 int c=0;
 for(int z=0;z<m;z++)if(z!=i){
  int w=V[z],d=w*m;
  for(int a=1;a<d;a+=m){
   bool ok=true;for(int j=0;j<m;j++)if(j!=z&&j!=i){
     int r=(ll)a*V[j]%d;if(r<w||r>d-w||(r==w&&j<z)){ok=false;break;}
   }
   if(ok)c++;
  }
 }
 return c;
}
vector<seg> supply(int i){
 int b=V[i];vector<seg>L;
 for(int z=0;z<m;z++)if(z!=i){
  int u=V[z],d=u*n;
  for(int p=0;p<u;p++){
   int a=p*n+1,h=((ll)a*b+d/2)/d;
   if(abs((ll)a*b-(ll)d*h)>=u)continue;
   for(int w=0;w<m;w++)if(w!=i){
    int v=V[w];
    int q=(ll)v*a/d;
    if((ll)(n*q+1)*u>(ll)a*v)continue;
    int e=(q+1)*n-1;
    if((ll)e*b>=(ll)(n*h+1)*v||(ll)e*u>(ll)(n*p+n-1)*v)continue;
    if((ll)(m*p+1)*v>(ll)(m*q+m-1)*u || (ll)(m*q+1)*u>(ll)(m*p+m-1)*v)continue;
    L.push_back({{a,d},{e,n*v},i});
   }
  }
 }
 sort(L.begin(),L.end());return L;
}
// Enumerate all left endpoints at 1/m, optionally expand same turns to 1/n.
// The maximum width suffices to cover every value in the remaining ray.
rat longest(int nrows,int expand){
 rat best{0,1};int h=expand?n:m;
 for(int z=0;z<nrows;z++){
  int w=V[z],d=m*w;
  for(int a=1;a<d;a+=m){
    bool ok=true;
    for(int j=0;j<nrows;j++){
      int r=(ll)a*V[j]%d;
      if(r<w || r>d-w || (r==w&&j<z)){ok=false;break;}
    }
    if(!ok)continue;
    rat l{0,1},r{1,1};
    for(int j=0;j<nrows;j++){
      int v=V[j];ll p=(ll)a*v/d;
      l=max(l,rat{p*h+1,h*v});
      r=min(r,rat{(p+1)*h-1,h*v});
    }
    assert(!(r<l)); best=max(best,rat{r.a*l.d-l.a*r.d,r.d*l.d});
  }
 }
 return best;
}
ll ceildiv(ll a,ll b){assert(b>0); return (a+b-1)/b;}
ll roots=0,stems=0,leaf=0,top=0,other=0,cross=0,miss=0;int vh=0,bh=0;
void closeleaf(){
 leaf++;
 for(int i=m-1;i>=0;i--){
  int cnt=demand(i);auto S=supply(i);
  if(cnt>cap(S)){if(i==m-1)top++;else other++;return;}
 }
 // Only a joint count can still certify a shortage.
 vector<seg>L;int cnt=0;
 for(int j=0;j<m;j++){
   cnt+=demand(j);auto S=supply(j);L.insert(L.end(),S.begin(),S.end());
 }
 sort(L.begin(),L.end());
 if(cnt>cap(L)){cross++;return;}
 ++miss;
 if(miss<=10){cout<<"survivor";for(int j=0;j<m;j++)cout<<" "<<V[j];cout<<endl;}
}
void solve(){
 ++roots;
 auto W=longest(m-2,0);
 if(W.a<=0){cerr<<"no strict root"<<endl;exit(4);}
 int V0=ceildiv((2LL*n+4LL*m)*W.d,n*m*W.a);
 vh=max(vh,V0);
 assert(V0<2000000);
 for(int v=V[m-3]+1;v<V0;v++){
    V[m-2]=v;stems++;
    auto X=longest(m-1,1);
    if(X.a<=0){cerr<<"empty child"<<endl;exit(5);}
    int B0=ceildiv(2LL*X.d,n*X.a);bh=max(bh,B0);
    assert(B0<2000000);
    for(int b=v+1;b<B0;b++){
        V[m-1]=b;closeleaf();
    }
 }
}
void core(int i,int low,int L){
 if(i==m-2){solve();return;}
 for(int u=low;u<=L-(m-3-i);u++){V[i]=u;core(i+1,u+1,L);}
}
int main(int argc,char**argv){
 if(argc==2 && string(argv[1])=="sol"){
  int tmp[]={1,27720,55440,271657,271703};
  n=6;m=5;copy(tmp,tmp+m,V);
  vector<seg> J;
  int sum=0,sub=0,low=0;
  for(int i=m-1;i>=0;--i){
    auto A=supply(i);sum+=demand(i);
    cout<<"Sol "<<V[i]<<" "<<demand(i)<<" "<<cap(A)<<endl;
    J.insert(J.end(),A.begin(),A.end());
    if(i==m-2){sort(J.begin(),J.end());sub=sum;low=cap(J);}
  }
  sort(J.begin(),J.end());
  cout<<"top2 "<<sub<<" "<<low<<" all "<<sum<<" "<<cap(J)<<endl;
  auto W=longest(m-2,0);auto Y=longest(m-1,1);
  cout<<"rays "<<((wide)n*m*V[m-2]*W.a>=(2*n+4*m)*W.d)<<" "<<((wide)n*V[m-1]*Y.a>=2*Y.d)<<endl;
  return 0;
 }
 if(argc!=3)return 2;
 n=atoi(argv[1]);m=n-1;int L=atoi(argv[2]);
 int bound[]={60,50,39,33,28,25,23,22,21,20};
 if(n<5||n>14||L>bound[n-5]||L<n-3)return 2;
 core(0,1,L);
 assert(leaf==top+other+cross+miss);
 cout<<n<<" "<<L<<" "<<roots<<" "<<stems<<" "<<leaf<<" "<<top<<" "<<other<<" "<<cross<<" "<<miss<<" "<<vh<<" "<<bh<<endl;
}
