'use strict';
// KEY-22. BigInt only for velocities, cell coordinates and rational arithmetic.
const md=(a,b)=>(a%b+b)%b, abs=x=>x<0n?-x:x;
function gd(a,b){while(b)[a,b]=[b,a%b];return a}
function ok(z,msg='check'){if(!z)throw Error(msg)}
function D3(W,a,d){
 const N=BigInt(W.length+1);
 return a>0n&&a<d&&W.every(w=>{let r=md(w*a,d);return N*r>=d&&N*(d-r)>=d})
}
function bez(W){
 let g=0n,c=[];
 for(let w of W){
  let a=g,b=w,u=1n,x=0n,v=0n,y=1n;
  while(b){let r=a/b;[a,b]=[b,a%b];[u,x]=[x,u-r*x];[v,y]=[y,v-r*y]}
  c=c.map(t=>t*u);c.push(v);g=a
 }
 ok(g===1n);return c
}
const dot=(x,y)=>x.reduce((u,v,i)=>u+v*y[i],0n);
function collision(W,budget=null){
 const m=W.length,n=BigInt(m+1),Q=n*(n-1n)/2n,H=Q**BigInt(m-1);
 ok(m>=2&&W.every(x=>x>0n));const u=bez(W);ok(dot(u,W)===1n);
 let seen=new Map(),count=0n;
 for(let a=0n;;a++){
  let active=false;
  for(let i=0;i<m;i++)if(a<W[i]){
   active=true;
   if(budget!==null&&count>=budget)return {kind:'timeout',count};
   count++;
   let y=W.map((w,k)=>k<i?a*w/W[i]+1n:(a*w+W[i]-1n)/W[i]);
   const c=md(dot(u,y),Q),rho=y.map((v,j)=>md(v-c*W[j],Q));
   ok(md(dot(rho,u),Q)===0n);
   const key=rho.join(','), prev=seen.get(key);
   if(prev){
    let {a:b,i:j,y:z,c:f}=prev;
    let den=Q*W[i]*W[j],num=a*W[j]-b*W[i]-(c-f)*W[i]*W[j];
    let s=W.map((w,k)=>{let t=y[k]-z[k]-(c-f)*w;ok(t%Q===0n);return t/Q});
    let errors=W.map((w,k)=>num*w-den*s[k]);
    ok(errors.every(x=>Q*abs(x)<=den));
    let h=0,l=-1;
    for(let k=1;k<m;k++)if(s[k]*W[h]<s[h]*W[k])h=k;
    for(let k=0;k<m;k++)if(s[k]*W[h]>s[h]*W[k]&&(l<0||s[k]*W[l]<s[l]*W[k]))l=k;
    ok(l>=0);
    const P=W[h]+W[l],R=s[h]+s[l],C=W.map((w,k)=>R*w-P*s[k]);
    ok(C.every(x=>x!==0n)&&C[h]===-C[l]);
    const child=C.filter((_,k)=>k!==l).map(abs);
    return {kind:'collision',Q,H,count,i,a,j,b,c,f,num,den,s,h,l,P,R,C,child}
   }
   seen.set(key,{i,a,c,y});
   ok(count<=H)
  }
  if(!active)return {kind:'injective',count}
 }
}
function lift(W,r,A,D){
 ok(D3(r.child,A,D));
 let c=(2n*r.P*A+D)/(2n*D),d=r.den*D;
 let a=md(r.R*A*r.den+r.num*(c*D-r.P*A),d);
 ok(D3(W,a,d),'lift failed');
 let g=gd(a,d);return [a/g,d/g]
}
function test(){
 let tables=0,hits=0,extra=0,witnesses=0,equality=0,example=null,equalExample=null;
 function visit(W){
  if(W.reduce(gd)!==1n)return;
  tables++;
  let m=W.length,n=BigInt(m+1),Q=n*(n-1n)/2n,H=Q**BigInt(m-1);
  const sum=W.reduce((x,y)=>x+y),z=collision(W);
  if(z.kind!=='collision'){ok(sum<=H);return}
  hits++;
  let nontrivial=sum>H&&W.every(x=>x<=H);
  if(nontrivial)extra++;
  let good=0;
  for(let d=2n;d<=18n;d++)for(let a=1n;a<d;a++)if(gd(a,d)===1n&&D3(z.child,a,d)){
   const pair=lift(W,z,a,d);good++;witnesses++;
   const [x,y]=pair;
   let report=()=>({W,...z,A:a,D:d,out:pair});
   if(nontrivial&&sum===H+1n&&m===3&&!example&&new Set(W).size===3)example=report();
   if(W.some(w=>{let r=x*w%y;return n*r===y||n*(y-r)===y})){
    equality++;if(!equalExample)equalExample=report()
   }
  }
 }
 for(let [m,B] of [[2,16],[3,24],[4,12]]){
  function rec(W,l){if(W.length===m)return visit(W);
   for(let j=l;j<=B;j++)rec(W.concat(BigInt(j)),j)}
  rec([],1)
 }
 return {tables,hits,extra,witnesses,equality,example,equalExample}
}
const render=x=>JSON.stringify(x,(k,t)=>typeof t==='bigint'?String(t):t,2);

// Ordinal positions are zero-based for start, stop is exclusive.
// k is a target number of assigned distinct primes in a row.
function packing(N,P,start,k,r){
 const m=N-1,H=BigInt(m*N/2)**BigInt(m-1),size=m*(k-1)+r;
 const B=P.slice(start,start+size),pr=A=>A.reduce((x,y)=>x*BigInt(y),1n);
 ok(B.length===size&&r>=1&&r<=m);
 ok(B.every((p,i)=>{if(p<=N||i&&p<=B[i-1])return false;for(let d=2;d*d<=p;d++)if(p%d===0)return false;return true}));
 let small=pr(B.slice(0,k+1)),lhs=BigInt(r)**BigInt(r)*pr(B.slice(0,k*r)),rhs=H**BigInt(r);
 ok(small>H&&lhs>rhs);return {N,H,k,r,start,size,small,lhs,rhs,B}
}
function packs(P){return [[8,22,3,2],[9,17,4,1],[10,4,5,1],[10,0,5,2]].map(([n,...a])=>packing(n,P[n],...a))}
// Check the projection and the transfer on extra boundary inputs. 
function stress(){
 let tests=[];
 for(let m=2;m<=15;m++){
  let n=BigInt(m+1),Q=n*(n-1n)/2n,H=Q**BigInt(m-1);
  const W=Array.from({length:m},(_,i)=>BigInt(i+1)); 
  W[m-1]=H+1n-W.slice(0,-1).reduce((a,b)=>a+b,0n);
  let found=collision(W,5000n);
  let lifted=null;
  if(found.kind==='collision'){
   const g=found.child.reduce(gd);
   outer:for(let d=2n;d<=6n*n;d++)for(let a=1n;a<d;a++)if(D3(found.child,a,d*g)){
    lifted=lift(W,found,a,d*g);break outer
   }
  }
  ok(lifted!==null);tests.push([n,found.kind,found.count,lifted]);
 }
 return tests
}

const P={"8":[367,379,383,389,397,419,431,463,487,499,503,509,521,541,547,557,563,569,587,593,599,601,607,613,619,631,641,643,647,653,659,661,673,677,683,691,701,709,719,727,733,739,743,751,757,761,769,773,787,797],"9":[383,389,397,409,419,431,439,443,449,457,463,467,479,487,491,499,503,521,541,547,557,563,569,571,587,593,599,601,607,613,617,619,631,641,643,647,653,659,661,673,677,683,691,701,709,719,727,733,739,743,751,757,761,769,773,787,797,809,811,821,823,827,829,839,853,857,859,863,877,881,883],"10":[269,367,373,409,421,443,449,457,491,499,503,509,523,547,557,563,571,577,587,593,599,601,607,613,619,631,661,677,683,691,701,709,727,739,743,751,757,769,773,787,797,809,811,821,827,839,853,857,859,863,877,881,883,887]};
console.log(render({test:test(),boundary:stress(),packs:packs(P)}));
