#include <stdio.h>
typedef long long L; int N,R,V[16];
int ok(L a,L d){for(int i=0;i<R;i++){L r=(a*V[i])%d,m=r<d-r?r:d-r;if((L)N*m<d)return 0;}return 1;}
int has(){for(int i=0;i<R;i++){L w=V[i];for(L k=0;k<w;k++){L a=N*k+1,d=N*w;if(2*a>d)break;if(ok(a,d))return 1;}}return 0;}
int main(){for(N=4;N<=9;N++){R=N;for(int i=0;i<R;i++)V[i]=i+1;printf("N=%d (1..N) 共 N 行：有解=%d；",N,has());R=N-1;printf("(1..N-1)：有解=%d\n",has());}}
