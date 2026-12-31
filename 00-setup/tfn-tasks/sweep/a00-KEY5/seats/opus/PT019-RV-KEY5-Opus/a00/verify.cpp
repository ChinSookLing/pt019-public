// Independent finite check: scale by a common denominator, intersect bands from
// left to right, construct candidate slots starting from RIGHT supports, and
// count disjoint slots from right to left. Also finds actual escapes.
#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <string>
using namespace std;
using Z=__int128_t;using ll=long long;
struct Cell {Z x,y,l,r;};  // stronger and relaxed
using cells=vector<Cell>;
int m,N,w[18];
struct Bands{Z d;cells a;};
Z maximum(Z x,Z y){return x>y?x:y;}
Z minimum(Z x,Z y){return x<y?x:y;}
int ceilq(Z x,Z y){assert(x>=0&&y>0&&x<2000000*y);return int((x+y-1)/y);}
Bands init(){return {m*N,{{0,m*N,0,m*N}}};}
Bands append(const Bands& A,int v){
 int q=v/gcd(v,(int)(A.d/(N*m)%v));
 Z d=A.d*q;assert(d%((Z)v*m*N)==0 && d < ((Z)1<<100));
 Z h=d/v, x=h/m, l=h/N;
 cells out;
 for(auto old:A.a){
   Z a=old.x*q,c=old.y*q,L=old.l*q,R=old.r*q;
   for(int k=(int)(a/h);k<v&&k*h+x<=c;++k){
     Z u=maximum(a,k*h+x),z=minimum(c,(k+1)*h-x);
     if(u<=z)out.push_back({u,z,maximum(L,k*h+l),minimum(R,(k+1)*h-l)});
   }
 }
 return {d,move(out)};
}
Bands child(int omit){
 Bands a=init();
 for(int i=m-1;i>=0;--i)if(i!=omit)a=append(a,w[i]);
 return a;
}
int capacity(int omit,const Bands &B){
 int b=w[omit];Z d=B.d*b,F=d/(N*b);
 vector<pair<Z,Z>> slots;
 for(int j=0;j<m;j++)if(j!=omit){
  int v=w[j]; Z V=d/v;
  for(int z=1;z<=v;z++){
    Z r=z*V-V/N;
    Z h=(r+d/(2*b))/(d/b),ctr=h*(d/b);
    if(r>ctr-F && r<ctr+F)for(int i=0;i<m;i++)if(i!=omit){
      int u=w[i]; Z U=d/u,p=r/U;
      Z l=p*U+U/N;
      if(l<=ctr-F||r>(p+1)*U-U/N||l<(z-1)*V+V/N)continue;
      if(maximum(p*U+U/m,(z-1)*V+V/m)>minimum((p+1)*U-U/m,z*V-V/m))continue;
      slots.push_back({l,r});
    }
  }
 }
 sort(slots.rbegin(),slots.rend());
 Z last=d+1;int total=0;
 for(auto I:slots)if(I.second<last){last=I.first;total++;}
 return total;
}
bool win(int omit,const Bands& A){
 int b=w[omit];Z s=A.d*b,c=A.d/N;
 for(auto e:A.a){
   Z t=e.l*b;
   Z k=(t+c)/A.d;
   t=maximum(t,k*A.d+c);
   if(t>e.r*b)continue;
   assert(t>0&&t<s);
   for(int j=0;j<m;j++){
     Z r=t*w[j]%s;assert(N*minimum(r,s-r)>=s);
   }
   return true;
 }
 return false;
}
ll roots=0,stems=0,leaves=0,top=0,other=0;int max1=0,max2=0;
void leaf(){
 leaves++;
 for(int i=m-1;i>=0;i--){
   auto A=child(i);
   if((int)A.a.size()>capacity(i,A)){
    assert(win(i,A));if(i==m-1)top++;else other++;
    return;
   }
 }
 cerr<<"No single-row capacity gap"<<endl;exit(4);
}
void solve(const Bands& A){
 roots++;Z longest=0;
 for(auto I:A.a)longest=maximum(longest,I.y-I.x);
 const int K=ceilq(A.d*(2*N+4*m),longest*m*N);
 max1=max(max1,K);
 for(int v=w[m-3]+1;v<K;v++){
   w[m-2]=v;stems++;auto B=append(A,v);
   Z Y=0;
   for(auto I:B.a){assert(I.l<I.x&&I.x<=I.y&&I.y<I.r);Y=maximum(Y,I.r-I.l);}
   int J=ceilq(2*B.d,Y*N);max2=max(max2,J);
   for(int b=v+1;b<J;b++){w[m-1]=b;leaf();}
 }
}
void rootsloop(int i,int L,const Bands& A){
 if(i==m-2){solve(A);return;}
 for(int v=(i?w[i-1]+1:1);v<=L-m+3+i;v++){
   w[i]=v;rootsloop(i+1,L,append(A,v));
 }
}
int main(int argc,char**argv){
 if(argc==2 && string(argv[1])=="sol"){
  N=6;m=5;int V[]={1,27720,55440,271657,271703};copy(V,V+5,w);
  for(int i=4;i>=0;i--){auto C=child(i);cout<<"Sol "<<w[i]<<" "<<C.a.size()<<" "<<capacity(i,C)<<endl;assert(win(i,C));}return 0;
 }
 if(argc!=3)return 2;
 N=atoi(argv[1]);m=N-1;int L=atoi(argv[2]);
 int bound[]={60,50,39,33,28,25,23,22,21,20};
 if(N<5||N>14||L>bound[N-5]||L<N-3)return 2;
 rootsloop(0,L,init());
 cout<<N<<" "<<L<<" "<<roots<<" "<<stems<<" "<<leaves<<" "<<top<<" "<<other<<" 0 0 "<<max1<<" "<<max2<<endl;
}
