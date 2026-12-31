#include "engine.h"
int main(){
for(n=3;n<=17;n++){
 N=n+1;
 int cases=0;
 for(int D=1;D<=20;D++) for(int A=D+1;A<=260;A++)if(gcd(D,A)==1)
 for(int skip=0;skip<n;skip++){
    int k=0;
    v[k++]=D;
    for(int i=0;i<n;i++)if(i!=skip)v[k++]=A+i*D;
    cases++;
    if(allbad()){
     cout<<"found "; for(int i=0;i<n;i++)cout<<v[i]<<" ";cout<<endl;return 0;
    }
 }
 cout<<n<<" "<<cases<<endl;
}
}
