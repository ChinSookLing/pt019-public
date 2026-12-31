// Exhaustive finite TEST. Only the fixed boxes in main are accepted.
// At each success construct and verify one certificate on all original rows.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
using I = long long;
struct Box{
    int n, B, v[12]={};
    I total=0;
    explicit Box(int a, int b):n(a),B(b){}
    bool checked(I a,I d){
        assert(0<a && a<d);
        for(int t=0;t<n-1;t++){
            I r=a*v[t]%d;
            assert(n*std::min(r,d-r)>=d);
        }
        return true;
    }
    bool attach(int s,I p,I q){
        I l=0,f=1,r=1,g=1;
        for(int i=0;i<n-1;i++) if(i!=s){
            I j=p*v[i]/q, d=n*v[i];
            if((n*j+1)*f>d*l){l=n*j+1; f=d;}
            if((n*j+n-1)*g<r*d){r=n*j+n-1; g=d;}
        }
        assert(l*q<=p*f && p*g<=r*q);
        I a=l*v[s]%f;
        if(n*std::min(a,f-a)>=f)return checked(l,f);
        I k=(n*v[s]*l+f)/(n*f);
        I x=n*k+1,d=n*v[s];
        if(x*g>r*d)return false;
        assert(l*d<=x*f);
        return checked(x,d);
    }
    bool check(){
        int m=n-1;
        for(int i=0;i<m;i++)for(int j=0;2*j<v[i];j++){
            I p=j*m+1,q=m*v[i];
            int s=-1;
            for(int l=0;l<m;l++) if(l!=i){
                I y=p*v[l]%q;
                if(y<v[i]||q-y<v[i]){
                    if(s!=-1){s=-2;break;}
                    s=l;
                }
            }
            if(s==-1)return checked(p,q);
            if(s>=0&&attach(s,p,q))return true;
        }
        return false;
    }
    void gen(int i,int a){
        if(i==n-1){
            ++total;
            if(!check()){
                std::fprintf(stderr,"miss at N=%d:",n);
                for(int j=0;j<n-1;j++)std::fprintf(stderr," %d",v[j]);
                std::abort();
            }
            return;
        }
        for(int w=a;w<=B-n+i+2;w++){v[i]=w;gen(i+1,w+1);}
    }
};
int main(){
    int b[]={90,68,49,39,34,32,30,27};
    I t[8]={};
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<8;i++){
        Box z(i+5,b[i]);z.gen(0,1);
        t[i]=z.total;
    }
    I sum=0;
    for(int i=0;i<8;i++){
        I e=1;
        for(int j=1;j<=i+4;j++)e=e*(b[i]+1-j)/j;
        assert(e==t[i]);sum+=t[i];
        std::printf("N=%d B=%d checked=%lld\n",i+5,b[i],t[i]);
    }
    std::printf("TEST PASS. %lld explicit D3 certificates checked.\n",sum);
}
