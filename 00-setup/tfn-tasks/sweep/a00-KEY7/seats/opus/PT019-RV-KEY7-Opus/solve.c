/* 读入 "N r v1..vr"，在完整端点族上做 D3；输出 N、是否有解、首解。 */
#include <stdio.h>
typedef long long L; typedef __int128 W;
int main(){int N,r;L V[64];long cnt=0,fail=0;
 while(scanf("%d %d",&N,&r)==2){for(int i=0;i<r;i++)scanf("%lld",&V[i]);cnt++;int found=0;L fa=0,fd=0;
  /* 先按速度从小到大试 */
  for(int pass=0;pass<r&&!found;pass++){int bi=-1;L bv=0;for(int i=0;i<r;i++){int used=0;/* 选第 pass 小 */}
  }
  for(int i=0;i<r&&!found;i++){L w=V[i];for(L k=0;k<w;k++){W a=(W)N*k+1,d=(W)N*w;if(2*a>d)break;int ok=1;
     for(int j=0;j<r;j++){W x=(a*(V[j]%d))%d;W m=x<d-x?x:d-x;if((W)N*m<d){ok=0;break;}}
     if(ok){found=1;fa=(L)a;fd=(L)d;break;}}}
  if(!found){fail++;printf("NOSOL N=%d:",N);for(int i=0;i<r;i++)printf(" %lld",V[i]);printf("\n");}
 }
 printf("表 %ld，端点族无解 %ld\n",cnt,fail);}
